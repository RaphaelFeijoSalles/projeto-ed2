import random
from statistics import mean, stdev
from time import perf_counter
from funcoes import Funcao, decodificar, fitness, quantidade_variaveis
from genetico import gerar_populacao, algoritmo_genetico
from grafico import mostrar_grafico, mostrar_evolucao


def mostrar_populacao(funcao, populacao):
    print("\n", funcao.value.capitalize())
    for individuo in populacao:
        bits = "".join(str(bit) for bit in individuo)
        valores = decodificar(individuo, funcao)
        coordenadas = " | ".join(f"x{i+1} = {valor:.4f}" for i, valor in enumerate(valores))
        print(bits, "|", coordenadas, "| fitness =", round(fitness(individuo, funcao), 6))


def testar_funcao(funcao, parametros, preferencias):
    tamanho = parametros.tamanho_cromossomo * quantidade_variaveis(funcao)
    populacao = gerar_populacao(parametros.tamanho_populacao, tamanho)
    if preferencias.mostrar_populacao:
        mostrar_populacao(funcao, populacao)
    inicio = perf_counter()
    melhor, historico_melhor, historico_media = algoritmo_genetico(
        populacao, funcao, parametros, preferencias.mostrar_geracoes)
    tempo = perf_counter() - inicio
    print(f"\n{funcao.value.capitalize()} | Melhor solução: {''.join(map(str, melhor))}")
    print("Valores:", ", ".join(f"{x:.6f}" for x in decodificar(melhor, funcao)))
    print(f"Fitness final: {fitness(melhor, funcao):.8f} | Tempo: {tempo:.4f} s")
    if preferencias.mostrar_historico:
        mostrar_evolucao(historico_melhor, historico_media, funcao)
    if preferencias.mostrar_grafico:
        mostrar_grafico(melhor, funcao)
    return melhor, historico_melhor, historico_media


def testar_todas(parametros, preferencias):
    for funcao in Funcao:
        testar_funcao(funcao, parametros, preferencias)


def comparar_execucoes(funcao, parametros, quantidade, preferencias):
    resultados = []
    tempos = []
    for numero in range(quantidade):
        random.seed(numero + 1)
        inicio = perf_counter()
        melhor, historico_melhor, historico_media = algoritmo_genetico(funcao=funcao, parametros=parametros)
        tempos.append(perf_counter() - inicio)
        resultados.append(fitness(melhor, funcao))
        print(f"Teste {numero + 1}: fitness = {resultados[-1]:.8f} | tempo = {tempos[-1]:.4f} s")
    random.seed()
    print(f"Melhor fitness: {min(resultados):.8f}")
    print(f"Média: {mean(resultados):.8f}")
    print(f"Desvio-padrão: {stdev(resultados) if len(resultados) > 1 else 0:.8f}")
    print(f"Tempo médio: {mean(tempos):.4f} s")
