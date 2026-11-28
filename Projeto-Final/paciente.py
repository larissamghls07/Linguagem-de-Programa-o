class Paciente:
    def __init__(self, id=None, nomecompleto=None, datanascimento=None, cpf=None, conveniomedico=None, telefone=None, alergias=None):
        self.__id = id
        self.__nomecompleto = nomecompleto
        self.__datanascimento = datanascimento
        self.__cpf = cpf
        self.__conveniomedico = conveniomedico
        self.__telefone = telefone 
        self.__alergias = alergias 

    def get_id(self):
        return self.__id

    def get_nomecompleto(self):
        return self.__nomecompleto

    def get_datanascimento(self):
        return self.__datanascimento

    def get_cpf(self):
        return self.__cpf 

    def get_conveniomedico(self):
        return self.__conveniomedico

    def get_telefone(self):
        return self.__telefone 

    def get_alergias(self):
        return self.__alergias

    def set_id(self, id):
        self.__id = id 

    def set_nomecompleto(self, nomecompleto):
        self.__nomecompleto = nomecompleto 

    def set_datanascimento(self, datanascimento):
        self.__datanascimento = datanascimento

    def set_cpf(self, cpf):
        self.__cpf = cpf

    def set_conveniomedico(self, conveniomedico):
        self.__conveniomedico = conveniomedico

    def set_telefone(self, telefone):
        self.__telefone = telefone

    def set_alergias(self, alergias):
        self.__alergias = alergias

    def __str__(self):
        return f"Paciente [ID: {self.__id}, Nome Completo: {self.__nomecompleto}, Data de Nascimento: {self.__datanascimento}, CPF: {self.__cpf}, Convênio Médico: {self.__conveniomedico}, Telefone: {self.__telefone}, Alergias: {self.__alergias}]"


    