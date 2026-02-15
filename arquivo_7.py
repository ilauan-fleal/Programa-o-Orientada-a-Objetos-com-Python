#PROGRAMA PARA MODIFICAR O ATRIBUTO DE UMA CLASSE

class Funcionario:
    contagem = 0
    def __init__(self,nome):
        self._Name = nome #DEFININDO UM ATRIBUTO PRIVADO PARA A CLASSE
        print(nome, "foi contratado.\n")
        Funcionario.contagem += 1
        print("O número total de funcionários é de:", Funcionario.contagem)

opcao = 1
lista = []
while (opcao):
    opcao = int(input("0. Sair\n 1. Criar Funcionário\n"))
    if opcao == 1:
        n = input("Insira o nome:")
        lista.append(Funcionario(n))
    elif opcao == 0:
        print("Ok, programa encerrado.\n")
        exit(1)




