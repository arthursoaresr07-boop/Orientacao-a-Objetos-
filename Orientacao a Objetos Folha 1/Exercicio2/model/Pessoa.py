class Pessoa:
    def __init__(self, sexo, peso, altura):
        self.__sexo = sexo
        self.__peso = peso
        self.__altura = altura

    def getSexo(self):
        return self.__sexo

    def setSexo(self, sexo):
        self.__sexo = sexo

    def getPeso(self):
        return self.__peso

    def setPeso(self, peso):
        self.__peso = peso

    def getAltura(self):
        return self.__altura

    def setAltura(self, altura):
        self.__altura = altura

    def calcularImc(self):
        imc = self.__peso / (self.__altura ** 2)
        resultado = ""

        
        if self.__sexo == "F":
            if imc < 19.1:
                resultado = "abaixo do peso"
            elif imc >= 19.1 and imc < 25.8:
                resultado = "no peso normal"
            elif imc >= 25.8 and imc < 27.3:
                resultado = "marginalmente acima do peso"
            elif imc >= 27.3 and imc < 32.3:
                resultado = "acima do peso ideal"
            elif imc >= 32.3:
                resultado = "obeso"

        
        if self.__sexo == "M":
            if imc < 20.7:
                resultado = "abaixo do peso"
            elif imc >= 20.7 and imc < 26.4:
                resultado = "no peso normal"
            elif imc >= 26.4 and imc < 27.8:
                resultado = "marginalmente acima do peso"
            elif imc >= 27.8 and imc < 31.1:
                resultado = "acima do peso ideal"
            elif imc >= 31.1:
                resultado = "obeso"

        return resultado