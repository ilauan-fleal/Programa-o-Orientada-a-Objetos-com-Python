#MELHORANDO O SISTEMA FINANCEIRO HIPOTÉTICO EM PYTHON
class ContaBancaria:
  
    def __init__(self):
        self.saldo = 0.0
        print("Conta criada!\n")
    def Depositar(self, valor):
        if(valor > 0):
            self.saldo = self.saldo + valor
        else:
            print("Não é possível depositar 0 ou menos na conta!\n")
    def Sacar(self, valor):
        if(valor <= self.saldo):
            self.saldo = self.saldo - valor
        else:
            print(f"Valor insuficiente, você tem: R$ %.2f" % self.saldo)
    def Exibir(self):
        return self.saldo

p = ContaBancaria()

escolha = 1

while escolha:
    print("0. Sair\n")
    print("1. Exibir saldo.\n")
    print("2. Depositar valor.\n")
    print("3. Sacar valor.\n")
    escolha = int(input())
    if (escolha == 1):
        print(f"Saldo: R$ %.2f " % p.Exibir())
    elif (escolha == 2):
        n = float(input("VALOR PARA DEPOSITAR:\n"))
        p.Depositar(n)
    elif (escolha == 3):
        d = float(input("VALOR PARA SACAR:\n"))
        p.Sacar(d)
    elif(escolha == 0):
        print("Ok, programa encerrado!\n")
        exit(1)
    else:
        print("Opção inválida escolha, de novo!")
        print("0. Sair\n")
        print("1. Exibir saldo.\n")
        print("2. Depositar valor.\n")
        print("3. Sacar valor.\n")
        escolha = int(input())
