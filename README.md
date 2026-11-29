# 🐍 Linguagem de Programação

Este repositório contém os materiais, exercícios e projetos desenvolvidos na disciplina de **Linguagem de Programação**.

## 📌 Sobre a Disciplina
A disciplina é uma **continuação direta de Algoritmos e Python**, avançando no desenvolvimento de software e estruturação de código. O foco principal atual está no estudo e construção de **Interfaces Gráficas (GUI)** utilizando as bibliotecas:
- **Tkinter**
- **PySimpleGUI**

---

## 🛠️ Tecnologias e Ferramentas
- **Linguagem:** Python 3.10.12
- **GUIs:** Tkinter, PySimpleGUI
- **Ambiente de Desenvolvimento:** VS Code / Terminal Linux
- **Controle de Versão:** Git & GitHub

---

# Sistema de Cadastro de Pacientes (CRUD)

Aplicação desktop desenvolvida em Python com interface gráfica (`Tkinter`) e banco de dados relacional (`SQLite`), estruturada no padrão arquitetural **DAO (Data Access Object)** para realizar as operações completas de **CRUD** (Create, Read, Update e Delete) de registros de pacientes.

## Funcionalidades (CRUD)

* **Create (Incluir):** Cadastro de novos pacientes com validação de campos obrigatórios e armazenamento de ID, nome completo, data de nascimento, CPF, convênio médico, telefone e alergias/observações.
* **Read (Consultar):** Busca de pacientes cadastrados pelo ID, preenchendo automaticamente o formulário na interface para visualização ou edição.
* **Update (Atualizar):** Edição de dados de pacientes já existentes no banco a partir de uma consulta prévia.
* **Delete (Excluir):** Remoção de registros de pacientes da base de dados pelo ID.

## Tecnologias e Estrutura do Projeto

* **Linguagem:** Python 3
* **Interface Gráfica:** `tkinter` e `tkcalendar` (`DateEntry`)
* **Banco de Dados:** SQLite (`sqlite3`)
* **Arquitetura:**
  * `cria_base.py` — Script responsável pela criação do banco de dados (`cadastro.db`) e da tabela `PACIENTES`.
  * `paciente.py` — Classe modelo (`Paciente`) com encapsulamento e métodos *getters* e *setters*.
  * `paciente_dao.py` — Camada de acesso a dados (`PacienteDAO`) isolando as instruções SQL (`INSERT`, `SELECT`, `UPDATE`, `DELETE`) com consultas parametrizadas.
  * `cadastro.py` — Interface gráfica principal e controle de fluxo da aplicação.

## Como Executar

1. Instale a dependência do calendário (caso ainda não tenha):
   ```bash
   pip install tkcalendar

2. Gere o banco de dados inicial:
   ```bash
   python3 cria_base.py

3. Inicie a aplicação:
   ```bash
   python3 cadastro.py

## Como executar com Docker (Linux / X11) 

1. Gere o banco de dados inicial na raíz do projeto (caso ainda não exista), se não criar pode gerar um conflito depois. 
   ```bash
   python3 cria_base.py

2. Contrua a imagem Docker: 
   ```bash
   docker build -t pacientes-crud .

3. Libere o acesso local ao servidor gráfico X11 e execute o container montando o volume do cadastro.db para manter os dados salvos no host:
   ```bash
   xhost +local:docker
docker run --rm \
  -e DISPLAY=$DISPLAY \
  -v /tmp/.X11-unix:/tmp/.X11-unix \
  -v "$(pwd)/cadastro.db:/app/cadastro.db" \
  pacientes-crud

 

---
## ✒️ Autora
Desenvolvido por **Larissa Magalhães de Azevedo**.
