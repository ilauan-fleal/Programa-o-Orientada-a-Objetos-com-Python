#CRIANDO NOVO PROTÓTIPO DE SISTEMA FINANCEIRO EM PYTHON

#ESSA É A CLASSE GERAL DO SISTEMA

class ContaBancaria:
    def __init__(self):
        #AQUI O ATRIBUTO SALDO É INICIALIZADO COM O VALOR IGUAL A ZERO
        self.saldo = 0

    def getSaldo(self):
        return self.saldo
    


#CRIANDO CLASSE QUE IRÁ HERDAR AS CARACTERÍSTICAS DA CLASSE PRINCIPAL


class ContaPF(ContaBancaria):
    def __init__(self):
        ContaBancaria.__init__(self)
    
    def setSaldo(self, valor):
        self.saldo = self.saldo + (valor - 5)


#CRIANDO NOVA CLASSE QUE IRÁ HERDAR AS CARACTERÍSTICAS DA CLASSE PRINCIPAL


class ContaPJ(ContaBancaria):
    def __init__(self):
        ContaPF.__init__(self)
    def setSaldo(self, valor):
        self.saldo = self.saldo + (valor - 10)

while(1):
    print("Escolha uma opção, dentre as possíveis abaixo:\n") 
    print("1 --> CRIAR CONTA PESSOA FÍSICA(PF).\n")
    print("2 --> CRIAR CONTA PJ.\n")
    opt = int(input())
    if(opt == 1):
        conta = ContaPF()
        break
    elif(opt == 2):
        conta = ContaPJ()
        break
    else:
        print("Dado inválido.\n")
        continue

#NOVO LOOPING

while(1):
    print("Ok, agora, escolha uma dentre as novas opções")
    print("1. Ver saldo.\n")
    print("2. Sacar/Depositar.\n")
    opt = int(input())
    if opt == 1:
        print(f" R$ %.2f " % conta.getSaldo())
    elif opt == 2:
        valor = float(input("Digite o valor para movimentar:\n"))
        conta.setSaldo(valor)

