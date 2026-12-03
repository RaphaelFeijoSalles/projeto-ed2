import random
from statistics import mean, stdev
from time import perf_counter
from funcoes import Funcao, decodificar, fitness, quantidade_variaveis
from genetico import gerar_populacao, algoritmo_genetico
from grafico import mostrar_graficos


def motivo_parada(historico, parametros):
    if parametros.fitness_alvo > 0 and historico[-1] <= parametros.fitness_alvo:
        return "Fitness alvo atingido"
    if parametros.geracoes_sem_melhoria > 0 and len(historico) > parametros.geracoes_sem_melhoria:
        ultimos = historico[-(parametros.geracoes_sem_melhoria + 1):]
        if max(ultimos) - min(ultimos) <= 1e-12:
            return "Estagnação"
    return "Limite de gerações"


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
    resultado = fitness(melhor, funcao)
    print(f"\n{funcao.value.capitalize()} | Melhor solução: {''.join(map(str, melhor))}")
    print("Valores:", ", ".join(f"{x:.6f}" for x in decodificar(melhor, funcao)))
    print(f"Fitness final: {resultado:.8f} | Tempo: {tempo:.4f} s")
    print(f"Parada: {motivo_parada(historico_melhor, parametros)} | Gerações executadas: {len(historico_melhor) - 1}")
    mostrar_graficos(melhor, historico_melhor, historico_media, funcao,
                    preferencias.mostrar_historico, preferencias.mostrar_grafico)
    return {
        "funcao": funcao.value.capitalize(),
        "fitness": resultado,
        "tempo": tempo,
        "valores": decodificar(melhor, funcao),
        "melhor_inicial": historico_melhor[0],
        "melhor_final": historico_melhor[-1],
        "geracoes": len(historico_melhor) - 1,
        "motivo": motivo_parada(historico_melhor, parametros),
    }


def testar_todas(parametros, preferencias):
    resultados = []
    for funcao in Funcao:
        print(f"\n{'=' * 55}\nIniciando {funcao.value.capitalize()}\n{'=' * 55}")
        resultados.append(testar_funcao(funcao, parametros[funcao], preferencias))

    print("\n" + "=" * 75)
    print("RESUMO FINAL - COMPARAÇÃO DAS TRÊS FUNÇÕES")
    print("=" * 75)
    print(f"{'Função':<14} {'Fitness inicial':>16} {'Fitness final':>16} {'Gerações':>10} {'Tempo (s)':>12}")
    for resultado in resultados:
        print(f"{resultado['funcao']:<14} {resultado['melhor_inicial']:>16.6f} "
              f"{resultado['melhor_final']:>16.6f} {resultado['geracoes']:>10} {resultado['tempo']:>12.4f}")
    print("\nValores encontrados:")
    for resultado in resultados:
        coordenadas = ", ".join(f"{x:.6f}" for x in resultado["valores"])
        print(f"{resultado['funcao']}: ({coordenadas}) | fitness = {resultado['fitness']:.8f}")
    print("O mínimo teórico das três funções é 0. Os fitness não medem a mesma dificuldade.")


def comparar_execucoes(funcao, parametros, quantidade, preferencias):
    resultados = []
    tempos = []
    for numero in range(quantidade):
        random.seed(numero + 1)
        inicio = perf_counter()
        melhor, historico_melhor, historico_media = algoritmo_genetico(funcao=funcao, parametros=parametros)
        tempos.append(perf_counter() - inicio)
        resultados.append(fitness(melhor, funcao))
        print(f"Teste {numero + 1}: fitness = {resultados[-1]:.8f} | tempo = {tempos[-1]:.4f} s | gerações = {len(historico_melhor) - 1} | parada = {motivo_parada(historico_melhor, parametros)}")
    random.seed()
    print(f"Melhor fitness: {min(resultados):.8f}")
    print(f"Média: {mean(resultados):.8f}")
    print(f"Desvio-padrão: {stdev(resultados) if len(resultados) > 1 else 0:.8f}")
    print(f"Tempo médio: {mean(tempos):.4f} s")
