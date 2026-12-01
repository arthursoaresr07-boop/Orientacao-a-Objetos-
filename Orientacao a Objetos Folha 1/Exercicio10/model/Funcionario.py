import calendar
from datetime import datetime


class Funcionario:
    # O que é obrigatório e o que é opcional:
    # - Cargo: obrigatório, todo funcionário tem um cargo (vem no construtor)
    # - Ocorrências: opcional, o funcionário pode ter nenhuma
    # - Dependentes: opcional, o funcionário pode ter nenhum
    def __init__(self, nome, cargo):
        self.__nome = nome
        self.__cargo = cargo
        self.__ocorrencias = []
        self.__dependentes = []

    def getNome(self):
        return self.__nome

    def setNome(self, nome):
        self.__nome = nome

    def getCargo(self):
        return self.__cargo

    def setCargo(self, cargo):
        self.__cargo = cargo

    def addOcorrencias(self, ocorrencia):
        self.__ocorrencias.append(ocorrencia)

    def addDependentes(self, dependente):
        self.__dependentes.append(dependente)

    def calcularSalarioLiquido(self, mes, ano):
        #  começa pelo salário bruto do cargo
        salario = self.getCargo().getSalarioBruto()

        #  soma acréscimos e tira descontos só das ocorrências do mês e ano
        for ocorrencia in self.__ocorrencias:
            data = ocorrencia.getData()
            if data.month == mes and data.year == ano:
                salario = salario + ocorrencia.getAcrescimo()
                salario = salario - ocorrencia.getDesconto()

        #  R$ 100,00 por dependente com menos de 18 anos
        # a idade é calculada no último dia do mês
        ultimoDia = calendar.monthrange(ano, mes)[1]
        dataReferencia = datetime(ano, mes, ultimoDia)

        for dependente in self.__dependentes:
            nascimento = dependente.getDataNascimento()
            idade = dataReferencia.year - nascimento.year

            # se ainda não fez aniversário até essa data, tira 1 ano
            if dataReferencia.month < nascimento.month:
                idade = idade - 1
            if dataReferencia.month == nascimento.month and dataReferencia.day < nascimento.day:
                idade = idade - 1

            if idade < 18:
                salario = salario + 100

        # 4) devolve o resultado
        return salario