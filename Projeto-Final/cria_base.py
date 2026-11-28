import sqlite3

def criar_banco():
  conexao = sqlite3.connect('cadastro.db')
  cursor = conexao.cursor()

  sql_criar_tabela = """
      CREATE TABLE IF NOT EXISTS PACIENTES(
          id integer primary key autoincrement,
          nomecompleto text not null,
          datanascimento date not null,
          cpf text unique not null,
          conveniomedico text default 'Particular',
          telefone integer,
          alergias text not null
      );
      """
  try:
    cursor.execute(sql_criar_tabela)
    conexao.commit()
    print("Banco de dados 'cadastro.db' e tabela 'PACIENTES' criados com sucesso!")
  except sqlite3.Error as erro:
    print(f"Erro ao criar a tabela: {erro}")
  finally:
    conexao.close()

#programa principal
criar_banco()