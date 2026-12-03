# EsToDoList

Sistema web para organizar tarefas escolares, permitindo cadastrar, editar, concluir e acompanhar atividades por categoria, prazo e prioridade. 

<!-- Depois de tirar os prints (veja a seção "Telas"), você pode colocar o print da lista aqui, logo abaixo do título. -->

**Autor(a):** \[Gustavo Oller Simão Pereiraz]
**Turma:** \[Ex.: Técnico em Desenvolvimento de Sistemas, 2026/2]
**Unidades curriculares:** Projetos de Software I - Programação Back-end - Banco de Dados
**Professores:** João Paulo Lepinsk de Macedo | Rafael Ribas de Lima
**Escola:** SENAI/SESI Itapeva

\---

## Sobre o projeto

<!-- Escreva 3 a 5 linhas com as suas palavras: qual problema o sistema resolve, quem usa e o que dá para fazer nele. Não copie do enunciado. -->

O EsToDoList é um sistema desenvolvido para ajudar os alunos a organizar suas tarefas escolares de maneira simples e prática.
O sistema permite cadastrar atividades, informar sua categoria, prazo e prioridade, além de acompanhar o andamento de cada tarefa.
Também é possível editar informações, excluir tarefas, marcar atividades como concluídas e reabrir tarefas que já foram finalizadas.
O projeto foi desenvolvido como atividade acadêmica, utilizando Python, Flask, MySQL e HTML.

## Funcionalidades

<!-- Marque com \[x] o que o SEU sistema faz hoje. Deixe \[ ] no que ainda não faz. Seja honesto(a): é isso que mostra a evolução do projeto. -->

- \[x] Entrar no sistema com login e sair (logout)
- \[x] Proteger as páginas: sem login, o sistema manda para a tela de entrada
- \[x] Cadastrar tarefa, com nome, descrição, categoria, prazo e prioridade
- \[x] Listar as tarefas, com a prioridade e o status de cada uma
- \[x] Validar o formulário (campos obrigatórios e prazo válido)
- \[x] Concluir tarefa
- \[x] Editar tarefa
- \[x] Excluir tarefa, com tela de confirmação
- \[x] Reabrir tarefa concluída (desafio da Aula 19)
- \[x] Publicar o sistema na internet (deploy), previsto para a próxima aula
- \[ ] \[Outra funcionalidade que você criou, se houver]

## Telas

<!--
Tire prints do sistema funcionando (tecla Windows + Shift + S) e salve na
pasta docs/prints do projeto. Troque os nomes abaixo pelos nomes dos seus
arquivos. Se a imagem não aparecer no GitHub, confira se o nome do arquivo
está igualzinho (maiúsculas e minúsculas contam) e se você fez o push da pasta.
Tire pelo menos: a tela de login, a lista de tarefas e o formulário.

|Login|Lista de tarefas|
|-|-|
|!\[Tela de login](prints/login)|!\[Lista de tarefas](prints/lista.png)|

|Nova tarefa|Tarefa concluída e botão Reabrir|
|-|-|
|!\[Formulário de nova tarefa](prints/tarefa.png)|!\[Tarefa concluída com o botão Reabrir](docs/prints/lista.png)|

## Tecnologias usadas

|Parte|Tecnologia|
|-|-|
|Linguagem|Python 3|
|Framework web|Flask|
|Páginas (templates)|HTML com Jinja|
|Estilo|Tailwind CSS (pela CDN) e um `style.css`|
|Banco de dados|MySQL|
|Conexão com o banco|mysql-connector-python|
|Controle de versão|Git e GitHub|

## Como rodar no seu computador

### O que você precisa ter instalado

* Python 3 (confira com `python --version`)
* MySQL Server e MySQL Workbench
* Git

### Passo a passo

**1. Baixe o projeto**

```
git clone https://github.com/\[SEU-USUARIO]/\[NOME-DO-REPOSITORIO].git
cd \[NOME-DO-REPOSITORIO]
```

**2. Instale as bibliotecas**

```
pip install flask mysql-connector-python
```

**3. Crie o banco de dados**

Abra o arquivo `scriptbd.sql` no MySQL Workbench e clique no raio para executar.

> \*\*Atenção:\*\* esse script apaga o banco `estodolist` e todas as tarefas cadastradas toda vez que é executado.

**4. Confira a conexão com o banco**

No arquivo `database.py`, na função `conectar`, confira se `host`, `user`, `password` e `database` são os do **seu** MySQL.

**5. Ligue o sistema**

```
python app.py
```

**6. Abra no navegador**

Acesse `http://localhost:5000`. O login de teste está definido no início do `app.py` (`ADMIN\_EMAIL` e `ADMIN\_SENHA`).

<!-- Se o seu projeto tem algum passo a mais (outro arquivo SQL, outra biblioteca, outra porta), acrescente aqui. Teste os passos em uma pasta nova para ter certeza de que funcionam. -->

## Estrutura do projeto

<!-- Confira se a árvore abaixo é a mesma da sua pasta. Se tiver arquivos a mais ou a menos, ajuste. -->

```
EsToDoList/
├── app.py                 # Rotas do site (o "cérebro")
├── database.py            # Funções que conversam com o banco (SQL)
├── scriptbd.sql           # Cria o banco e a tabela
├── static/
│   └── style.css          # Estilos próprios
├── templates/
│   ├── base.html          # Molde de todas as páginas
│   ├── \_mensagens.html    # Mensagens (flash) de aviso
│   ├── index.html         # Lista de tarefas
│   ├── formulario.html    # Cadastrar e editar tarefa
│   ├── confirmar\_exclusao.html
│   └── login.html
└── README.md
```

## Rotas do sistema

| Rota             | Método     | O que faz                                          |
| ---------------- | ---------- | -------------------------------------------------- |
| `/`              | GET        | Mostra a lista de tarefas                          |
| `/login`         | GET e POST | Mostra o formulário e confere e-mail e senha       |
| `/logout`        | GET        | Encerra o acesso e volta para o login              |
| `/adicionar`     | GET e POST | Mostra o formulário e cadastra a tarefa            |
| `/editar/<id>`   | GET e POST | Mostra o formulário preenchido e salva a alteração |
| `/concluir/<id>` | POST       | Muda o status da tarefa para Concluída             |
| `/reabrir/<id>`  | POST       | Volta a tarefa concluída para Pendente             |
| `/excluir/<id>`  | GET e POST | Pede a confirmação e apaga a tarefa                |

## Banco de dados

Tabela `tarefa`:

| Coluna       | Tipo         | Observação                                                    |
| ------------ | ------------ | ------------------------------------------------------------- |
| `idTarefa`   | INT          | Chave primária, numerada sozinha pelo MySQL                   |
| `nomeTarefa` | VARCHAR(30)  | Obrigatório                                                   |
| `descricao`  | VARCHAR(100) | Opcional                                                      |
| `categoria`  | VARCHAR(30)  | Obrigatório                                                   |
| `dataPrazo`  | DATE         | Obrigatório                                                   |
| `prioridade` | ENUM         | `ALTA`, `MEDIA` ou `BAIXA`                                    |
| `status`     | ENUM         | `Pendente`, `Concluída` ou `Não realizada` (padrão: Pendente) |

## Desafio da Aula 19: reabrir tarefa

<!-- Explique com as SUAS palavras. Duas ou três frases em cada item bastam. Não precisa colar o código. -->

**O problema:** \[Por que o botão Reabrir é útil? O que acontecia antes dele?]
Antes da implementação da funcionalidade de reabertura, uma tarefa que já havia sido concluída não podia voltar para o status pendente diretamente pelo sistema.
Isso poderia causar problemas caso o aluno concluísse uma tarefa por engano ou precisasse realizar a atividade novamente.
**Como resolvi:**

- Em `database.py`: \[O que faz a função `reabrir\_tarefa` e qual comando SQL ela usa?]
  foi criada a função reabrir_tarefa, responsável por atualizar o status da tarefa no banco de dados, utilizando um comando SQL UPDATE.
- Em `app.py`: \[O que a rota `/reabrir/<id>` confere antes de reabrir? Por que ela aceita só POST?]
  foi criada a rota /reabrir/<id>, que recebe o identificador da tarefa e chama a função responsável por reabri-la. A rota utiliza o método POST para realizar a alteração.
- Em `index.html`: \[Como o botão aparece só nas tarefas concluídas?]
  o botão Reabrir aparece somente nas tarefas que estão com o status Concluída.

**O que aprendi / maior dificuldade:** \[Com esse desafio, aprendi a atualizar o status de uma tarefa no banco de dados e a integrar uma nova funcionalidade entre o Python, o Flask e o HTML. A maior dificuldade foi fazer a rota funcionar corretamente e garantir que o botão Reabrir aparecesse somente nas tarefas concluídas.]

## Limitações conhecidas

<!-- Todo projeto real tem pontos a melhorar. Listar os seus mostra maturidade. Mantenha os dois primeiros e acrescente o que você notou. -->

- A chave secreta da sessão, a senha do MySQL e o login de teste ainda estão escritos **dentro do código**. Isso é aceitável só no seu computador. Antes de publicar o sistema na internet, esses segredos vão para variáveis de ambiente (assunto da próxima aula).
- Existe um único usuário de teste; não há cadastro de usuários.
- O sistema possui apenas um usuário de teste e ainda não possui cadastro de novos usuários.
- O sistema ainda não está publicado na internet.

## Próximos passos

- \[ ] Publicar o sistema na internet (deploy)
- \[ ] Mover os segredos do código para variáveis de ambiente
- \[ ] \[Uma ideia sua: filtrar por categoria, ordenar por prazo, buscar por nome...]

## Autor(a)

**\[Gustavo Oller Simão Pereira]**

- GitHub: [https://github.com/SEU-USUARIO](https://github.com/GustavoOllerSimao)
- E-mail: \[gustavo.oller.senai@gmail.com]

<!-- Projeto desenvolvido para fins de estudo na disciplina de Projetos de Software I. -->
