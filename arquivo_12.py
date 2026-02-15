#EXEMPLO DE CÓDIGO DE POLIMORFISMO EM PYTHON!

class Principal:
    #AQUI FOI DEFINIDA UMA CLASSE PRINCIPAL, PORÉM SEM O MÉTODO CONSTRUTOR
    def Texto(self):
        print("Essa é a classe principal.\n")


class SubClasse(Principal):
    def Texto(self):
        print("Essa é a subclasse.\n")


teste = SubClasse()

teste.Texto()
