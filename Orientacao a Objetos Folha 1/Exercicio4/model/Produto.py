class Produto:
    def __init__(self, nome, qtdeEstoque, estoqueMinimo, estoqueMaximo):
        self.__nome = nome
        self.__qtdeEstoque = qtdeEstoque
        self.__estoqueMinimo = estoqueMinimo
        self.__estoqueMaximo = estoqueMaximo

    def getNome(self):
        return self.__nome

    def setNome(self, nome):
        self.__nome = nome

    def getQtdeEstoque(self):
        return self.__qtdeEstoque

    def setQtdeEstoque(self, qtdeEstoque):
        self.__qtdeEstoque = qtdeEstoque

    def getEstoqueMinimo(self):
        return self.__estoqueMinimo

    def setEstoqueMinimo(self, estoqueMinimo):
        self.__estoqueMinimo = estoqueMinimo

    def getEstoqueMaximo(self):
        return self.__estoqueMaximo

    def setEstoqueMaximo(self, estoqueMaximo):
        self.__estoqueMaximo = estoqueMaximo

    def debitarEstoque(self, qtde):
        
        self.__qtdeEstoque = self.__qtdeEstoque - qtde

    def creditarEstoque(self, qtde):
        
        self.__qtdeEstoque = self.__qtdeEstoque + qtde

    def verificarEstoqueBaixo(self):
        
        if self.__qtdeEstoque < self.__estoqueMinimo:
            return True
        else:
            return False

    def verificarEstoqueInsuficiente(self, qtde):
        
        if qtde > self.__qtdeEstoque:
            return True
        else:
            return False

    def verificarEstoqueExcedente(self, qtde):
        
        if self.__qtdeEstoque + qtde > self.__estoqueMaximo:
            return True
        else:
            return False

    def vender(self, qtde):
        
        if self.verificarEstoqueInsuficiente(qtde) == True:
            print("Estoque insuficiente")
            return False

        
        self.debitarEstoque(qtde)

        
        if self.verificarEstoqueBaixo() == True:
            print("Estoque baixo")

        return True

    def comprar(self, qtde):
        
        if self.verificarEstoqueExcedente(qtde) == True:
            print("Estoque excedente")
            return False

        
        self.creditarEstoque(qtde)
        return True