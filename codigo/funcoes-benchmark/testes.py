import random
import unittest
from funcoes import Funcao, binario_para_real, fitness, decodificar
from genetico import algoritmo_genetico
from parametros import Parametros
from preferencias import Preferencias


class TestesLaboratorio(unittest.TestCase):
    def test_conversao(self):
        self.assertAlmostEqual(binario_para_real([1, 0, 0, 0, 0, 0, 0, 0, 0, 0], -5, 5), 0.0048875855)

    def test_tres_funcoes(self):
        for funcao in Funcao:
            parametros = Parametros()
            tamanho = parametros.tamanho_cromossomo * (2 if funcao == Funcao.ROSENBROCK else 1)
            individuo = [0] * tamanho
            self.assertEqual(len(decodificar(individuo, funcao)), 2 if funcao == Funcao.ROSENBROCK else 1)
            self.assertGreaterEqual(fitness(individuo, funcao), 0)

    def test_evolucao(self):
        for funcao in Funcao:
            random.seed(8)
            parametros = Parametros()
            melhor, historico, medias = algoritmo_genetico(funcao=funcao, parametros=parametros)
            self.assertEqual(len(historico), parametros.num_geracoes + 1)
            self.assertEqual(len(medias), len(historico))
            self.assertTrue(all(historico[i + 1] <= historico[i] for i in range(len(historico) - 1)))
            self.assertAlmostEqual(fitness(melhor, funcao), historico[-1])

    def test_parametros(self):
        parametros = Parametros()
        parametros.modificar("num_geracoes", 5)
        self.assertEqual(parametros.num_geracoes, 5)
        with self.assertRaises(ValueError):
            parametros.modificar("tamanho_torneio", 7)

    def test_preferencias(self):
        preferencias = Preferencias()
        self.assertFalse(preferencias.alternar("mostrar_populacao"))


if __name__ == "__main__":
    unittest.main()
