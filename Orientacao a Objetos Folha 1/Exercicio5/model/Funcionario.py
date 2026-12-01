class Funcionario:
    def __init__(self, nome):
        self.__nome = nome
        self.__dependentes = []

    def getNome(self):
        return self.__nome

    def setNome(self, nome):
        self.__nome = nome

    def addDependentes(self, dependente):
        self.__dependentes.append(dependente)

    def listarDependentes(self, dataAtual):
        print("Dependentes de " + self.__nome)
        for dependente in self.__dependentes:
            nascimento = dependente.getDataNascimento().strftime("%d/%m/%Y")
            proximo = dependente.proximoAniversario(dataAtual).strftime("%d/%m/%Y")
            dias = dependente.diasParaAniversario(dataAtual)
            diaSemana = dependente.diaSemanaAniversario(dataAtual)
            print(dependente.getNome() + " | nascimento: " + nascimento + " | próximo aniversário: " + proximo + " | faltam " + str(dias) + " dias | " + diaSemana)