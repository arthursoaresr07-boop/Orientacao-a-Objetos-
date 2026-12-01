class Pessoa:
    #a cidade natal e a escolaridade sao opcionais 
    def __init__(self, nome, cidadeNatal=None):
        self.__nome = nome
        self.__cidadeNatal = cidadeNatal
        self.__escolaridade = None

    def getNome(self):
        return self.__nome

    def setNome(self, nome):
        self.__nome = nome

    def getCidadeNatal(self):
        return self.__cidadeNatal

    def setCidadeNatal(self, cidadeNatal):
        self.__cidadeNatal = cidadeNatal

    def getEscolaridade(self):
        return self.__escolaridade

    def setEscolaridade(self, escolaridade):
        self.__escolaridade = escolaridade

    def cidadeNascimento(self):
        if self.__cidadeNatal == None:
            return "Não informado"
        return self.__cidadeNatal.getNome()

    def estadoNascimento(self):
        if self.__cidadeNatal == None:
            return "Não informado"
        return self.__cidadeNatal.getEstado().getNome()

    def paisNascimento(self):
        if self.__cidadeNatal == None:
            return "Não informado"
        return self.__cidadeNatal.getEstado().getPais().getNome()

    def escolaridadeDescricao(self):
        if self.__escolaridade == None:
            return "Não informado"
        return self.__escolaridade.getDescricao()