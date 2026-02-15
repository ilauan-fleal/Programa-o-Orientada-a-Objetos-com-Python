#AQUI SERÁ OBSERVADA UMA OUTRA POSSIBILIDADE DE CÓDIGO, PARA O ARQUIVO ANTERIOR

class Letra:
    #DEFININDO O ATRIBUTO DA CLASSE --> TOTAL DE LETRAS
    totalDeLetras = 0
    def __init__(self):
        print("Classe criada!\n")
    
    def DefineTotalDeLetras(self, total):
       
        self.totalDeLetras = total

    def ExibeLetras(self):
        return self.totalDeLetras

alpha = Letra()
delta = Letra()
total = int(input("Defina o total de letras para alpha e delta:\n"))
alpha.DefineTotalDeLetras(total)
delta.DefineTotalDeLetras(total)
print(f"Número de letras de alpha: %d\n" % alpha.ExibeLetras())
print(f"Número de letras de delta: %d\n" % delta.ExibeLetras())

