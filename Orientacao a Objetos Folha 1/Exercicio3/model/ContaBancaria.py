class ContaBancaria:
    def __init__(self, titular, saldo=0.0):
        self.__titular = titular
        self.__saldo = saldo
        self.__historico = []

    def getTitular(self):
        return self.__titular

    def getSaldo(self):
        return self.__saldo

    def depositar(self, valor):
        
        if valor > 0:
            self.__saldo = self.__saldo + valor
            self.__historico.append("Depósito de R$ " + str(valor))
            return True
        else:
            print("Valor inválido")
            return False

    def sacar(self, valor):
        
        if valor <= self.__saldo:
            self.__saldo = self.__saldo - valor
            self.__historico.append("Saque de R$ " + str(valor))
            return True
        else:
            print("Saldo insuficiente")
            return False

    def transferir(self, destino, valor):
        
        deuCerto = self.sacar(valor)

        
        if deuCerto == True:
            destino.depositar(valor)
            return True
        else:
            return False

    def exibirExtrato(self):
        print("Extrato de " + self.__titular)
        for operacao in self.__historico:
            print(operacao)
        print("Saldo atual: R$ " + str(self.__saldo))