from datetime import date
from flask import Flask, render_template, request, session, redirect, flash

from database import (
    consultar_tarefas,
    inserir_tarefa,
    buscar_tarefa,
    concluir_tarefa,
    alterar_tarefa,
    apagar_tarefa,
    reabrir_tarefa,
)

app = Flask(__name__)
app.secret_key = "gustavo"


# Dados de acesso do ADMIN
ADMIN_EMAIL = "gustavo.oller.senai@gmail.com"
ADMIN_SENHA = "123456"

CATEGORIAS = ["Escola", "Trabalho", "Projetos", "Pessoal", "Saúde", "Outros"]


# -----------------------------------------
# Validar os dados da tarefa
def validar_tarefa(nome, descricao, categoria, prazo, prioridade, prazo_atual=None):
    erros = []

    # Validar nome
    if len(nome) < 5 or len(nome) > 30 or nome.isdigit():
        erros.append("Nome: de 5 a 30 caracteres, não pode ser só números.")

    # Validar descrição
    if len(descricao) > 100:
        erros.append("Descrição: no máximo 100 caracteres.")

    # Validar categoria
    if len(categoria) < 5 or len(categoria) > 30 or categoria.isdigit():
        erros.append("Categoria: de 5 a 30 caracteres, não pode ser só números.")

    # Validar prioridade
    if prioridade not in ("ALTA", "MEDIA", "BAIXA"):
        erros.append("Prioridade inválida.")

    # Validar prazo
    if not prazo:
        erros.append("Informe uma data para a tarefa.")
    else:
        try:
            data_informada = date.fromisoformat(prazo)

            # Impedir datas anteriores ao dia atual,
            # exceto se for o prazo que já estava cadastrado.
            if data_informada < date.today() and prazo != prazo_atual:
                erros.append("O prazo não pode ser uma data passada.")

        except (ValueError, TypeError):
            erros.append("Data inválida.")

    return erros


# -----------------------------------------
# Página inicial
@app.route("/")
def home():
    if "login" not in session:
        return redirect("/login")

    tarefas = consultar_tarefas()

    return render_template("index.html", tarefas=tarefas)


# -----------------------------------------
# Rota de Login
@app.route("/login", methods=["GET", "POST"])
def login():

    if "login" in session:
        return redirect("/")

    if request.method == "GET":
        return render_template("login.html")

    # Receber os dados do formulário
    email = request.form.get("email", "").strip()
    senha = request.form.get("senha", "")

    # Verificar os dados do administrador
    if email == ADMIN_EMAIL and senha == ADMIN_SENHA:

        session["login"] = True

        return redirect("/")

    else:
        return render_template(
            "login.html", msgerro="E-mail ou senha estão incorretos!"
        )


# -----------------------------------------
# Rota Logout
@app.route("/logout")
def logout():

    session.clear()

    flash("Você saiu do sistema.")

    return redirect("/login")


# -----------------------------------------
# Adicionar tarefa
@app.route("/adicionar", methods=["GET", "POST"])
def adicionar():

    if request.method == "GET":
        return render_template(
            "formulario.html", categorias=CATEGORIAS, dados={}, erros=[]
        )

    # Receber os dados do formulário
    nome_tarefa = request.form.get("nome_tarefa", "").strip()
    descricao = request.form.get("descricao", "").strip()
    categoria = request.form.get("categoria", "").strip()
    data_prazo = request.form.get("data_prazo", "")
    prioridade = request.form.get("prioridade", "")

    # Validar os dados
    erros = validar_tarefa(nome_tarefa, descricao, categoria, data_prazo, prioridade)

    if erros:
        return render_template(
            "formulario.html", categorias=CATEGORIAS, dados=request.form, erros=erros
        )

    # Inserir no banco de dados
    if inserir_tarefa(nome_tarefa, descricao, categoria, data_prazo, prioridade):
        flash("Tarefa adicionada com sucesso!")

    else:
        flash("Não foi possível salvar. Confira a conexão com o banco.")

    return redirect("/")


# -----------------------------------------
# Concluir tarefa
@app.route("/concluir/<int:idtarefa>", methods=["POST"])
def concluir(idtarefa):

    tarefa = buscar_tarefa(idtarefa)

    if tarefa is None:
        flash("Tarefa não encontrada.")

    elif tarefa["status"] == "Concluída":
        flash("Não há o que concluir nessa tarefa.")

    elif concluir_tarefa(idtarefa):
        flash("Tarefa concluída. Bom trabalho!")

    else:
        flash("Não foi possível concluir a tarefa.")

    return redirect("/")


# -----------------------------------------
# Excluir tarefa
@app.route("/excluir/<int:idtarefa>", methods=["GET", "POST"])
def excluir(idtarefa):

    tarefa = buscar_tarefa(idtarefa)

    if tarefa is None:
        flash("Tarefa não encontrada.")
        return redirect("/")

    if request.method == "GET":
        return render_template("confirmar_exclusao.html", tarefa=tarefa)

    if apagar_tarefa(idtarefa):
        flash("Tarefa excluída.")
    else:
        flash("Não foi possível excluir a tarefa.")

    return redirect("/")


# -----------------------------------------
# Editar tarefa
@app.route("/editar/<int:idtarefa>", methods=["GET", "POST"])
def editar(idtarefa):

    tarefa = buscar_tarefa(idtarefa)

    if tarefa is None:
        flash("Tarefa não encontrada.")
        return redirect("/")

    # Exibir formulário preenchido
    if request.method == "GET":

        return render_template(
            "formulario.html", categorias=CATEGORIAS, dados=tarefa, erros=[]
        )

    # Receber os dados do formulário
    nome_tarefa = request.form.get("nome_tarefa", "").strip()

    # Se o nome estiver vazio, manter o nome atual
    nome_tarefa = nome_tarefa or tarefa["nome_tarefa"]

    descricao = request.form.get("descricao", "").strip()

    categoria = request.form.get("categoria", "").strip()

    # Manter o prazo atual se não for informado outro
    prazo_atual = tarefa["data_prazo"]

    if isinstance(prazo_atual, date):
        prazo_atual = prazo_atual.isoformat()

    data_prazo = request.form.get("data_prazo", "") or prazo_atual

    prioridade = request.form.get("prioridade", "")

    # Validar os dados
    erros = validar_tarefa(
        nome_tarefa, descricao, categoria, data_prazo, prioridade, prazo_atual
    )

    if erros:
        return render_template(
            "formulario.html", categorias=CATEGORIAS, dados=request.form, erros=erros
        )

    # Atualizar no banco de dados
    if alterar_tarefa(
        idtarefa, nome_tarefa, descricao, categoria, data_prazo, prioridade
    ):
        flash("Tarefa atualizada.")

    else:
        flash("Não foi possível atualizar a tarefa.")

    return redirect("/")

@app.route("/reabrir/<int:idTarefa>", methods=["POST"])
def reabrir(idTarefa):
    reabrir_tarefa(idTarefa)

    flash("Tarefa reaberta com sucesso!")

    return redirect("/")

# -----------------------------------------
# Proteger as rotas
@app.before_request
def proteger_rotas():

    # Rotas que podem ser acessadas sem login
    publicas = ("login", "static")

    if request.endpoint not in publicas and "login" not in session:
        return redirect("/login")


# -----------------------------------------
# Página de erro 404
@app.errorhandler(404)
def not_found(erro):

    return render_template("erro404.html"), 404


# -----------------------------------------
# Executar o sistema
if __name__ == "__main__":
    app.run(debug=True, port=5000)
