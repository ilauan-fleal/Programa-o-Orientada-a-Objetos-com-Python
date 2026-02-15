#SISTEMA FINANCEIRO HIPOTÉTICO USANDO POO EM PYTHON


class ContaBancaria:
    saldo = 0.0
    def __init__(self):
        print("Conta bancária , criada!\n")
    def depositar(self, x):
        if(x > 0):
            self.saldo = x
        else:
            print("Não é possível realizar depósitos de R$0,00 ou menos.\n")
    def ExibirSaldo(self):
        return self.saldo

cidadao = ContaBancaria()
print(f"O saldo inicial presente na conta era de R$ %.2f" % cidadao.ExibirSaldo())
n = float(input("Digite o valor a depositar:\n"))
cidadao.depositar(n)
print(f"O saldo atual é igual a: R$ %.2f" % cidadao.ExibirSaldo())
