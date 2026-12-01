from model.Aluno import Aluno


class AlunoEnsinoMedio(Aluno):
    def __init__(self, nome, matricula, nota1, nota2):
        super().__init__(nome, matricula, nota1, nota2)

    def aprovado(self):
        
        if self.calcularMedia() >= 6:
            return True
        else:
            return False