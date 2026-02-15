class Letra:
    #DEFININDO O ATRIBUTO DA CLASSE --> TOTAL DE LETRAS
    totalDeLetras = 0
    def __init__(self):
        print("Classe criada!\n")
    
    def DefineTotalDeLetras(self):
        total = int(input("Defina o total de letras para alpha e delta(respectivamente):\n"))
        self.totalDeLetras = total

    def ExibeLetras(self):
        return self.totalDeLetras

alpha = Letra()
delta = Letra()
alpha.DefineTotalDeLetras()
delta.DefineTotalDeLetras()
print(f"Número de letras de alpha: %d\n" % alpha.ExibeLetras())
print(f"Número de letras de delta: %d\n" % delta.ExibeLetras())