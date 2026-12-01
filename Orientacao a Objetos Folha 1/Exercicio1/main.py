from model.Funcionario import Funcionario


def principal():
    
    f = Funcionario("Ana", 3000.0, 500.0, 200.0)
    print(f.calcularSalarioLiquido())
    f.setSalarioBruto(3500.0)
    print(f.calcularSalarioLiquido())

    # segundo funcionário
    f2 = Funcionario("Bruno", 2500.0, 300.0, 150.0)
    print(f2.calcularSalarioLiquido())

    
    try:
        f.setSalarioBruto(-100.0)
    except ValueError as erro:
        print("Erro:", erro)

    
    f.nome = 'Outro'
    print(f.getNome())


if __name__ == '__main__':
    principal()