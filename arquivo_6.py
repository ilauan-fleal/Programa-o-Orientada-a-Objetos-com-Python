#LANÇAMENTO DE MOEDA
import random


class CaraCoroa:
    def __init__(self):
        self.face = 'Cara'
    def Lancar(self):
        if(random.randint(0,1)) % 2 == 0:
            self.face = 'Cara'
        else:
            self.face = 'Coroa'
        return self.face

moeda = CaraCoroa()
opcao = 1

class Dado:
    def __init__(self):
        self.face = 1
    def lancamento(self):
        return random.randint(1,6)

dado = Dado()


while opcao:
    opcao = int(input("0. Sair\n"
                      "1. Jogar de novo\n"
                      "2. Lançar dado\n"
                      ))

    if(opcao):
        print(moeda.Lancar())
    elif(opcao == 2):
        print(dado.lancamento())
    else:
        print("Opção inexistente, tente de novo.\n")
        opcao = int(input("0. Sair\n"
                      "1. Jogar de novo\n"
                      "2. Lançar dado\n"
                      ))




