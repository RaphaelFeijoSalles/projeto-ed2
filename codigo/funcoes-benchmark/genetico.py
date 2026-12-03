import random
from funcoes import fitness, quantidade_variaveis, Funcao
from parametros import Parametros


def gerar_individuo(tamanho):
    return [random.randint(0, 1) for _ in range(tamanho)]


def gerar_populacao(quantidade, tamanho):
    return [gerar_individuo(tamanho) for _ in range(quantidade)]


def selecao_torneio(populacao, tamanho_torneio=2, funcao=Funcao.SPHERE):
    candidatos = random.sample(populacao, tamanho_torneio)
    vencedor = min(candidatos, key=lambda x: fitness(x, funcao))
    return vencedor.copy()


def crossover(pai1, pai2, taxa_crossover):
    if random.random() < taxa_crossover:
        ponto = random.randint(1, len(pai1) - 1)
        filho1 = pai1[:ponto] + pai2[ponto:]
        filho2 = pai2[:ponto] + pai1[ponto:]
    else:
        ponto = None
        filho1 = pai1.copy()
        filho2 = pai2.copy()
    return filho1, filho2, ponto


def mutacao(individuo, taxa_mutacao):
    mutado = individuo.copy()
    for i in range(len(mutado)):
        if random.random() < taxa_mutacao:
            mutado[i] = 1 - mutado[i]
    return mutado


def algoritmo_genetico(populacao=None, funcao=Funcao.SPHERE, parametros=None, mostrar_geracoes=False):
    if parametros is None:
        parametros = Parametros()
    tamanho = parametros.tamanho_cromossomo * quantidade_variaveis(funcao)
    if populacao is None:
        populacao = gerar_populacao(parametros.tamanho_populacao, tamanho)
    if len(populacao) != parametros.tamanho_populacao or any(len(ind) != tamanho for ind in populacao):
        raise ValueError("A população não corresponde aos parâmetros da função")

    historico_melhor = []
    historico_media = []
    melhor_anterior = None
    sem_melhoria = 0
    for geracao in range(parametros.num_geracoes + 1):
        melhor = min(populacao, key=lambda x: fitness(x, funcao))
        melhor_fitness = fitness(melhor, funcao)
        media_fitness = sum(fitness(ind, funcao) for ind in populacao) / len(populacao)
        historico_melhor.append(melhor_fitness)
        historico_media.append(media_fitness)
        if melhor_anterior is not None:
            if melhor_fitness < melhor_anterior - 1e-12:
                sem_melhoria = 0
            else:
                sem_melhoria += 1
        melhor_anterior = melhor_fitness
        if mostrar_geracoes:
            print(f"Geração {geracao:02d} | Melhor fitness: {melhor_fitness:.6f} | "
                  f"Média: {media_fitness:.4f} | Melhor indivíduo: {''.join(map(str, melhor))}")
        if parametros.fitness_alvo > 0 and melhor_fitness <= parametros.fitness_alvo:
            break
        if parametros.geracoes_sem_melhoria > 0 and sem_melhoria >= parametros.geracoes_sem_melhoria:
            break
        if geracao == parametros.num_geracoes:
            break

        nova_populacao = [melhor.copy()]
        while len(nova_populacao) < parametros.tamanho_populacao:
            pai1 = selecao_torneio(populacao, parametros.tamanho_torneio, funcao)
            pai2 = selecao_torneio(populacao, parametros.tamanho_torneio, funcao)
            filho1, filho2, _ = crossover(pai1, pai2, parametros.taxa_crossover)
            nova_populacao.append(mutacao(filho1, parametros.taxa_mutacao))
            if len(nova_populacao) < parametros.tamanho_populacao:
                nova_populacao.append(mutacao(filho2, parametros.taxa_mutacao))
        populacao = nova_populacao

    melhor_final = min(populacao, key=lambda x: fitness(x, funcao))
    return melhor_final, historico_melhor, historico_media
