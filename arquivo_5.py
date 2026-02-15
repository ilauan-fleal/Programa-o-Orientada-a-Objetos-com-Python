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

while opcao:
    opcao = int(input("0. Sair\n"
                      "1. Jogar de novo\n"))

    if(opcao):
        print(moeda.Lancar())


