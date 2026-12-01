from model.Veiculo import Veiculo


class Moto(Veiculo):
    def __init__(self, placa, valor):
        super().__init__(placa, valor)

    def calcularAluguel(self, dias):
        total = self.getValor() * dias

        
        if dias < 30:
            total = total * 1.2

        
        if dias >= 30:
            total = total * 1.1

        return round(total, 2)