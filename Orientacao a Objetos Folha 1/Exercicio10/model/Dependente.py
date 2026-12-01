from datetime import datetime


class Dependente:
    def __init__(self, nome, dataNascimento):
        self.__nome = nome
        self.__dataNascimento = dataNascimento

    def getNome(self):
        return self.__nome

    def setNome(self, nome):
        self.__nome = nome

    def getDataNascimento(self):
        return self.__dataNascimento

    def setDataNascimento(self, dataNascimento):
        self.__dataNascimento = dataNascimento

    def proximoAniversario(self, dataAtual):
        # tira a hora da data 
        hoje = datetime(dataAtual.year, dataAtual.month, dataAtual.day)

        # aniversário deste ano
        aniversario = datetime(hoje.year, self.__dataNascimento.month, self.__dataNascimento.day)

        # se já passou, o próximo é no ano que vem 
        if aniversario < hoje:
            aniversario = datetime(hoje.year + 1, self.__dataNascimento.month, self.__dataNascimento.day)

        return aniversario

    def diasParaAniversario(self, dataAtual):
        hoje = datetime(dataAtual.year, dataAtual.month, dataAtual.day)
        aniversario = self.proximoAniversario(dataAtual)
        diferenca = aniversario - hoje
        return diferenca.days

    def diaSemanaAniversario(self, dataAtual):
        aniversario = self.proximoAniversario(dataAtual)
        dias = ["Segunda-feira", "Terça-feira", "Quarta-feira", "Quinta-feira", "Sexta-feira", "Sábado", "Domingo"]
        # weekday() devolve 0 para segunda, 1 para terça
        return dias[aniversario.weekday()]