#EXEMPLO DE CÓDIGO DE HERANÇA COM PYTHON

#A CLASSE VEÍCULO É A PRINCIPAL

class Veiculo:
    def __init__(self, tipo, modelo, km):
        self.tipo = tipo
        self.modelo = modelo
        self.km = km

#CRIANDO CLASSE MAIS ESPECÍFICA

class Carro(Veiculo):
    def __init__(self, tipo, modelo, km, portas):
        #CHAMADA DA CLASSE PRINCIPAL(VEÍCULO), DESSE MODO A CLASSE CARRO IRÁ HERDAR SEUS ATRIBUTOS
        Veiculo.__init__(self,tipo, modelo, km)
        self.portas = portas
    def Exibir(self):
        print(self.tipo, "modelo", self.modelo, "com", self.km , "km e rodados e", self.portas, "portas.")

palio = Carro("Carro" , "Palio", "10000", 2)
palio.Exibir()        