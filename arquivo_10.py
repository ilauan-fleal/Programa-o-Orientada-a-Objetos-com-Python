#CRIANDO MAIS UM EXEMPLO DE CÓDIGO DE HERANÇA EM PYTHON

#ESSA É A CLASSE PRINCIPAL

class Veiculo:
    def __init__(self, tipo, modelo, km):
        self.tipo = tipo
        self.modelo = modelo
        self.km = km


#ESSA É A CLASSE SECUNDÁRIA

class MotoCicleta(Veiculo):
    def __init__(self, tipo, modelo, km, cilindrada):
        Veiculo.__init__(self, tipo, modelo, km)
        self.cilindrada = cilindrada
    def Exibir(self):

        print(self.tipo, "modelo", self.modelo, "com", self.km, " km rodados e", self.cilindrada, "cilindradas.")
    
Moto = MotoCicleta("Veloz", "Ultrarápido", "120 km/h", "600")        
Moto.Exibir()