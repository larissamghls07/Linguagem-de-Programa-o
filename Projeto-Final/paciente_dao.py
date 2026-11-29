import sqlite3
from paciente import Paciente

'''
C reate (insert)
R ead   (select)
U ptade (update)
D elete (delete)

Uma maneira de organização. É o DAO (Data Access Object) que faz a comunicação com o banco de dados. Ele vai encapsular as operações e interações com o banco de dados, os comandos sql ficam isolados, uma camada intermediária entre a aplicação e o banco de dados.  
'''

class PacienteDAO:

    def incluir_paciente(self, paciente: Paciente):
        conexao = sqlite3.connect('cadastro.db')
        cursor = conexao.cursor()
        string_sql = "INSERT INTO PACIENTES (id, nomecompleto, datanascimento, cpf, conveniomedico, telefone, alergias) VALUES (?, ?, ?, ?, ?, ?, ?);"
        valores = (
            paciente.get_id(),
            paciente.get_nomecompleto(),
            paciente.get_datanascimento(),
            paciente.get_cpf(),
            paciente.get_conveniomedico(),
            paciente.get_telefone(),
            paciente.get_alergias()
        )
        try:
            cursor.execute(string_sql, valores)
            conexao.commit()
            return True
        except sqlite3.IntegrityError:
            print(f"Erro: o código {paciente.get_id()} já existe na tabela PACIENTES.")
            return False
        except sqlite3.Error as erro:
            print(f"Erro ao incluir paciente: {erro}")
            return False
        finally:
            conexao.close()

    def excluir_paciente(self, vid):
        conexao = sqlite3.connect('cadastro.db')
        cursor = conexao.cursor()
        string_sql = "DELETE FROM PACIENTES WHERE id = ?;"
        try:
            cursor.execute(string_sql, (vid,))
            conexao.commit()
            if cursor.rowcount == 0:
                print(f"Nenhum paciente encontrado com o código {vid}.")
                return False
            return True
        except sqlite3.Error as erro:
            print(f"Erro ao excluir paciente: {erro}")
            return False
        finally:
            conexao.close()

    def consultar_paciente(self, vid):
        conexao = sqlite3.connect('cadastro.db')
        cursor = conexao.cursor()
        string_sql = "SELECT * FROM PACIENTES WHERE id = ?;"
        paciente = Paciente()
        try:
            cursor.execute(string_sql, (vid,))
            resultado = cursor.fetchone()
            if resultado:
                paciente.set_id(resultado[0])
                paciente.set_nomecompleto(resultado[1])
                paciente.set_datanascimento(resultado[2])
                paciente.set_cpf(resultado[3])
                paciente.set_conveniomedico(resultado[4]) 
                paciente.set_telefone(resultado[5])
                paciente.set_alergias(resultado[6])
                return paciente
            return False
        except sqlite3.Error as erro:
            print(f"Erro ao consultar paciente: {erro}")
            return False
        finally:
            conexao.close()        

    def atualizar_paciente(self, paciente: Paciente):
        conexao = sqlite3.connect('cadastro.db')
        cursor = conexao.cursor()
        string_sql = "update pacientes set id = ?, nomecompleto = ?, datanascimento = ?, cpf = ?, conveniomedico = ?, telefone = ?, alergias = ? where id = ?;"
        valores = (
            paciente.get_id(),
            paciente.get_nomecompleto(),
            paciente.get_datanascimento(),
            paciente.get_cpf(),
            paciente.get_conveniomedico(),
            paciente.get_telefone(),
            paciente.get_alergias(),
            paciente.get_id()
        )
        try:
            cursor.execute(string_sql, valores)
            conexao.commit()
            if cursor.rowcount == 0:
                return False
            return True
        except sqlite3.Error as erro:
            print(f"Erro ao tentar atualizar o paciente: {erro}")
            return False
        finally:
            conexao.close()
