#MAIS UM EXEMPLO DE CÓDIGO DE POLIMORFISMO

class Principal:
    #AQUI FOI DEFINIDA UMA CLASSE PRINCIPAL, PORÉM SEM O MÉTODO CONSTRUTOR
    def Texto(self):
        print("Essa é a classe principal.\n")


class SubClasse(Principal):
    def Texto(self):
        print("Essa é a subclasse.\n")


class SubSubClasse(SubClasse):
    def Texto(self):
        print("Essa é a subsubclasse.\n")


#AQUI FOI CRIADO UM OBJETO DA CLASSE

NovoTexto = SubSubClasse()
NovoTexto.Texto()

