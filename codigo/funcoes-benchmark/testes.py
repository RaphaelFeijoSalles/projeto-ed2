import random
import unittest
from funcoes import Funcao, binario_para_real, fitness, decodificar
from genetico import algoritmo_genetico
from parametros import Parametros
from preferencias import Preferencias
from interface import aplicar_parametros
from laboratorio import motivo_parada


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
            parametros.fitness_alvo = 0
            parametros.geracoes_sem_melhoria = 0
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

    def test_parametros_independentes(self):
        parametros = {funcao: Parametros() for funcao in Funcao}
        aplicar_parametros([parametros[Funcao.SPHERE]], {"num_geracoes": 80})
        self.assertEqual(parametros[Funcao.SPHERE].num_geracoes, 80)
        self.assertEqual(parametros[Funcao.RASTRIGIN].num_geracoes, 30)
        self.assertEqual(parametros[Funcao.ROSENBROCK].num_geracoes, 30)
        aplicar_parametros(list(parametros.values()), {"taxa_mutacao": 0.05})
        self.assertTrue(all(p.taxa_mutacao == 0.05 for p in parametros.values()))

    def test_atualizacao_global_atomica(self):
        parametros = {funcao: Parametros() for funcao in Funcao}
        parametros[Funcao.SPHERE].modificar("tamanho_torneio", 6)
        with self.assertRaises(ValueError):
            aplicar_parametros(list(parametros.values()), {"tamanho_populacao": 4})
        self.assertTrue(all(p.tamanho_populacao == 6 for p in parametros.values()))

    def test_parada_fitness_alvo(self):
        parametros = Parametros()
        parametros.fitness_alvo = 100000
        parametros.num_geracoes = 30
        melhor, historico, medias = algoritmo_genetico(funcao=Funcao.SPHERE, parametros=parametros)
        self.assertEqual(len(historico), 1)
        self.assertEqual(motivo_parada(historico, parametros), "Fitness alvo atingido")

    def test_parada_estagnacao(self):
        parametros = Parametros()
        parametros.fitness_alvo = 0
        parametros.geracoes_sem_melhoria = 3
        parametros.num_geracoes = 30
        parametros.taxa_mutacao = 0
        parametros.taxa_crossover = 0
        populacao = [[0] * 10 for _ in range(parametros.tamanho_populacao)]
        melhor, historico, medias = algoritmo_genetico(populacao, Funcao.SPHERE, parametros)
        self.assertEqual(len(historico), 4)
        self.assertEqual(motivo_parada(historico, parametros), "Estagnação")

    def test_parada_por_geracoes(self):
        parametros = Parametros()
        parametros.fitness_alvo = 0
        parametros.geracoes_sem_melhoria = 0
        parametros.num_geracoes = 4
        melhor, historico, medias = algoritmo_genetico(funcao=Funcao.RASTRIGIN, parametros=parametros)
        self.assertEqual(len(historico), 5)
        self.assertEqual(motivo_parada(historico, parametros), "Limite de gerações")


if __name__ == "__main__":
    unittest.main()
