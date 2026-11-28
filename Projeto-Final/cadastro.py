from tkinter import *
from tkinter import messagebox, simpledialog
from tkcalendar import DateEntry



#funções do sistema

def habilita():
    pass

def desabilita():
    pass    

def limpa():
    pass    

def novo():
    pass

def cancelar():
    pass

def salvar():
    pass

def excluir():
    pass    

def buscar():
    pass    

# janela principal, o Tk() é o conswtrutor da janela, o title() é o título da janela, o configure() é a cor de fundo da janela. 
janela = Tk()
janela.title("Cadastro de Pacientes: Adicionar novo paciente")
janela.configure(bg="#C140DB")
#O geometry() é o tamanho da janela e a posição da janela na tela. A diferença e a escolha pela definição da posição da janela é que o código original utiliza a divisão inteira (//) para calcular a posição da janela. O winfo_screenwidth() e winfo_screenheight() são métodos que retornam a largura e altura da tela do usuário, respectivamente. 
largura = 500
altura = 430
largura_tela = janela.winfo_screenwidth()
altura_tela = janela.winfo_screenheight()
posicaox = (largura_tela - largura) // 2
posicaoy = (altura_tela - altura) // 2
#A posição da janela é calculada subtraindo a largura e altura da janela da largura e altura da tela, dividindo o resultado por 2 para centralizar a janela na tela. O resultado é passado para o método geometry() para definir o tamanho e a posição da janela.
janela.geometry(f"{largura}x{altura}+{posicaox}+{posicaoy}")
#A "{largura}x{altura}" define o tamanho da janela do monitor do usuário, e o "+{posicaox}+{posicaoy}" define a posição da janela dentro dessa tela do usuário. Segue essa formatação para seguir a sintaxe do método geometry() do Tkinter.

#Começo das partes individualizadas da parte gráfica, cada espaço que vai receber ou exibir os campos para o usuário. A Label() é o rótulo do campo, o bg é a cor de fundo do rótulo, o text é o texto do rótulo, e o place() é a posição do rótulo na janela. O Entry() é o campo de entrada de dados, o textvariable é a variável que vai receber o valor digitado no campo, e o width é a largura do campo. O place() é a posição do campo na janela.

#.place(x=30, y=30) decidi mudar pro grid pra ficar certinho e alinhado, o stick como "nsw" é pra tornar ele centralizado, o padx e pady é pra dar um espaçamento entre os campos, e o columnswpan é pra fazer o campo ocupar duas colunas, acho q vou retirar do nome completo, achei grande demais.

lblid = Label(janela, bg='#C140DB', text="ID do usuário:")
lblid.grid(row=0, column=0, stick="nsw", padx=(10, 5), pady=(10, 5))
id_usuario = StringVar(janela)
txtid_usuario = Entry(janela, textvariable=id_usuario, width=22)
txtid_usuario.grid(row=1, column=0, stick="nsw", padx=(10, 5))

#Vou criar um botão para buscar o respecitivo id, vou criar ele ao lado de onde eu coloquei o meu entry, então vou ajustar o meu x. 
btnbuscar = Button(janela, text="Buscar", command=buscar, width=10, height=1)
btnbuscar.grid(row=1, column=1, stick="nsw", padx=(10, 5))

lblnomecompleto = Label(janela, bg='#C140DB', text="Nome completo:")
lblnomecompleto.grid(row=2, column=0, stick="nsw", padx=(10, 5), pady=(10, 5))
nomecompleto = StringVar(janela)
txtnomecompleto = Entry(janela, textvariable=nomecompleto, width=22)
txtnomecompleto.grid(row=3, column=0, stick="w", padx=(10, 5), ipady=4)
#adicionar o ipad é pra tentar aumentar o tamanho do entry e deixar todos alinhados. 

lbldatanascimento = Label(janela, bg='#C140DB', text="Data de nascimento:")
lbldatanascimento.grid(row=2, column=1, stick="nsw", padx=(10, 5), pady=(10, 5))
datanascimento = StringVar(janela)
txtdatanascimento = DateEntry(janela,width=12, background='darkblue', foreground='white', borderwidth=2, date_pattern='dd/mm/yyyy', locale='pt_BR')
txtdatanascimento.grid(row=3, column=1, stick="nsw", padx=(10, 5), ipady=4)  

lblcpf = Label(janela, bg='#C140DB', text="CPF:")
lblcpf.grid(row=4, column=0, stick="nsw", padx=(10, 5), pady=(10, 5))
cpf = StringVar(janela)
txtcpf = Entry(janela, textvariable=cpf, width=22)
txtcpf.grid(row=5, column=0, stick="w", padx=(10, 5), ipady=4)

lblconveniomedico = Label(janela, bg='#C140DB', text="Convênio médico:")
lblconveniomedico.grid(row=4, column=1, stick="nsw", padx=(10, 5), pady=(10, 5))
conveniomedicos = ("Particular", "Unimed", "Bradesco Saúde", "Amil", "SulAmérica", "Hapvida", "NotreDame Intermédica", "Porto Seguro Saúde")
conveniomedico = StringVar(janela)
conveniomedico.set(conveniomedicos[0]) 
cboconveniomedico = OptionMenu(janela, conveniomedico, *conveniomedicos)
cboconveniomedico.grid(row=5, column=1, stick="nsw", padx=(10, 5), ipady=4)

lbltelefone = Label(janela, bg='#C140DB', text="Telefone para contato:")
lbltelefone.grid(row=6, column=0, columnspan=2, stick="nsw", padx=(10, 5), pady=(10, 5))
telefone = StringVar(janela)
txttelefone = Entry(janela, textvariable=telefone, width=22)
txttelefone.grid(row=7, column=0, stick="w", padx=(10, 5), ipady=4)

lblalergias = Label(janela, bg='#C140DB', text='Alergias ou observações importantes:')
lblalergias.grid(row=8, column=0, columnspan=2, stick="nsw", padx=(10, 5), pady=(10, 5))
alergias = StringVar(janela)
txtalergias = Text(janela, width=22, height=4, wrap=WORD, font=("Times New Roman", 10))
txtalergias.grid(row=9, column=0, stick="ew", columnspan=2, padx=(10, 10), ipady=4)

btnsalvarpaciente = Button(janela, text="Salvar paciente", command=salvar, width=13, height=1)
btnsalvarpaciente.grid(row=10, column=0, stick="nsw", padx=(10, 5), pady=(10, 5))

btnlimpar = Button(janela, text="Limpar", command=limpa, width=12, height=1)
btnlimpar.grid(row=10, column=1, stick="nsw", padx=(10, 5), pady=(10, 5))

btncancelar = Button(janela, text="Cancelar", command=cancelar, width=12, height=1)
btncancelar.grid(row=10, column=2, stick="nsw", padx=(10, 5), pady=(10, 5))


janela.mainloop()

