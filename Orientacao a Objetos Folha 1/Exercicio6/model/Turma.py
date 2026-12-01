class Turma:
    def __init__(self, codigo, professor, disciplina):
        self.__codigo = codigo
        self.__professor = professor
        self.__disciplina = disciplina
        self.__alunos = []

    def getCodigo(self):
        return self.__codigo

    def setCodigo(self, codigo):
        self.__codigo = codigo

    def getProfessor(self):
        return self.__professor

    def setProfessor(self, professor):
        self.__professor = professor

    def getDisciplina(self):
        return self.__disciplina

    def setDisciplina(self, disciplina):
        self.__disciplina = disciplina

    def addAluno(self, aluno):
        self.__alunos.append(aluno)

    def removeAluno(self, aluno):
        self.__alunos.remove(aluno)

    def nomeProfessor(self):
        return self.__professor.getNome()

    def nomesAlunos(self):
        nomes = []
        for aluno in self.__alunos:
            nomes.append(aluno.getNome())
        return nomes

    def alunoEstaNaTurma(self, aluno):
        for a in self.__alunos:
            if a == aluno:
                return True
        return False