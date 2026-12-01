import unittest
from model.Pessoa import Pessoa



class TestePessoa(unittest.TestCase):

    
    def testMulherAbaixoDoPeso(self):
        self.assertEqual(Pessoa("F", 15.0, 1.0).calcularImc(), "abaixo do peso")
        self.assertEqual(Pessoa("F", 19.0, 1.0).calcularImc(), "abaixo do peso")

    def testMulherNoPesoNormal(self):
        self.assertEqual(Pessoa("F", 19.1, 1.0).calcularImc(), "no peso normal")
        self.assertEqual(Pessoa("F", 25.7, 1.0).calcularImc(), "no peso normal")

    def testMulherMarginalmenteAcima(self):
        self.assertEqual(Pessoa("F", 25.8, 1.0).calcularImc(), "marginalmente acima do peso")
        self.assertEqual(Pessoa("F", 27.2, 1.0).calcularImc(), "marginalmente acima do peso")

    def testMulherAcimaDoPesoIdeal(self):
        self.assertEqual(Pessoa("F", 27.3, 1.0).calcularImc(), "acima do peso ideal")
        self.assertEqual(Pessoa("F", 32.2, 1.0).calcularImc(), "acima do peso ideal")

    def testMulherObesa(self):
        self.assertEqual(Pessoa("F", 32.3, 1.0).calcularImc(), "obeso")
        self.assertEqual(Pessoa("F", 40.0, 1.0).calcularImc(), "obeso")

    
    def testHomemAbaixoDoPeso(self):
        self.assertEqual(Pessoa("M", 15.0, 1.0).calcularImc(), "abaixo do peso")
        self.assertEqual(Pessoa("M", 20.6, 1.0).calcularImc(), "abaixo do peso")

    def testHomemNoPesoNormal(self):
        self.assertEqual(Pessoa("M", 20.7, 1.0).calcularImc(), "no peso normal")
        self.assertEqual(Pessoa("M", 26.3, 1.0).calcularImc(), "no peso normal")

    def testHomemMarginalmenteAcima(self):
        self.assertEqual(Pessoa("M", 26.4, 1.0).calcularImc(), "marginalmente acima do peso")
        self.assertEqual(Pessoa("M", 27.7, 1.0).calcularImc(), "marginalmente acima do peso")

    def testHomemAcimaDoPesoIdeal(self):
        self.assertEqual(Pessoa("M", 27.8, 1.0).calcularImc(), "acima do peso ideal")
        self.assertEqual(Pessoa("M", 31.0, 1.0).calcularImc(), "acima do peso ideal")

    def testHomemObeso(self):
        self.assertEqual(Pessoa("M", 31.1, 1.0).calcularImc(), "obeso")
        self.assertEqual(Pessoa("M", 40.0, 1.0).calcularImc(), "obeso")