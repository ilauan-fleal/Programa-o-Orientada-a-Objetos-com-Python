class Funcionario:
    def __init__(self, nome):
        #AQUI É DEFINIDO UM ATRIBUTO PRIVADO PARA A CLASSE FUNCIONÁRIO(NAME)
        self._Name = nome
    def RetornaNome(self):
        return self._Name


class Empresa:
    funcionarios = []
    def __init__(self):
        print("Empresa em funcionamento.\n")
    def Contratar(self):
        nome = input("Insira seu nome:\n")
        self.funcionarios.append(Funcionario(nome))

    def Exibir(self):
        for funcionario in self.funcionarios:
            print(Funcionario.RetornaNome(funcionario))    
    


x = Empresa()

while(1):
        
        print("Escolha uma dentre as opções:\n")
        print("1. Contratar.\n")
        print("2. Exibir lista de funcionários.\n")
        op = int(input())
        if(op == 1):

            x.Contratar()
        elif(op == 2):
            x.Exibir()
        else:
            print("Opção inválida!\n")
