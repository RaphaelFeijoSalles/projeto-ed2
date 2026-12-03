from funcoes import fitness, Funcao
from genetico import gerar_populacao, algoritmo_genetico, TAMANHO_POPULACAO, TAMANHO_CROMOSSOMO
from grafico import mostrar_grafico
from interface import mostrar_populacao

populacao = gerar_populacao(TAMANHO_POPULACAO, TAMANHO_CROMOSSOMO)
mostrar_populacao("Sphere", populacao)
mostrar_populacao("Rastrigin", gerar_populacao(TAMANHO_POPULACAO, TAMANHO_CROMOSSOMO))
mostrar_populacao("Rosenbrock", gerar_populacao(TAMANHO_POPULACAO, TAMANHO_CROMOSSOMO * 2))
