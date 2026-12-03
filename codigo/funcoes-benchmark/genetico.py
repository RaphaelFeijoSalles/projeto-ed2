import random
from funcoes import fitness, Funcao



def gerar_individuo(tamanho):
    return [random.randint(0, 1) for _ in range(tamanho)]


def gerar_populacao(quantidade, tamanho):
    return [gerar_individuo(tamanho) for _ in range(quantidade)]


def selecao_torneio(populacao, tamanho_torneio=2, funcao=Funcao.SPHERE):
    candidatos = random.sample(populacao, tamanho_torneio)
    vencedor = min(candidatos, key=lambda x: fitness(x, funcao))
    return vencedor.copy()  # Evita modificar o pai original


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


# Codificando pensando no sphere
# Depois pensar em generalizacoes
def algoritmo_genetico(populacao=None, funcao=Funcao.SPHERE, parametros: tuple):
    
    TAMANHO_POPULACAO, TAMANHO_CROMOSSOMO, NUM_GERACOES, TAMANHO_TORNEIO, TAXA_CROSSOVER, TAXA_MUTACAO = parametros
    
    if populacao is None:
        populacao = gerar_populacao(TAMANHO_POPULACAO, TAMANHO_CROMOSSOMO)

    historico_melhor = []
    historico_media = []

    for geracao in range(NUM_GERACOES + 1):
        melhor = min(populacao, key=lambda x: fitness(x, funcao))
        melhor_fitness = fitness(melhor, funcao)
        media_fitness = sum(fitness(ind, funcao) for ind in populacao) / len(populacao)

        historico_melhor.append(melhor_fitness)
        historico_media.append(media_fitness)

        print(f"Geração {geracao:02d} | "
              f"Melhor fitness: {melhor_fitness:.6f} | "
              f"Média: {media_fitness:.4f} | "
              f"Melhor indivíduo: {''.join(map(str, melhor))}")

        # Para quando atingir o limite de geracoes
        if geracao == NUM_GERACOES:
            break

        # Elitismo: mantém o melhor indivíduo sem mutação.
        nova_populacao = [melhor.copy()]

        while len(nova_populacao) < TAMANHO_POPULACAO:
            pai1 = selecao_torneio(populacao, TAMANHO_TORNEIO, funcao)
            pai2 = selecao_torneio(populacao, TAMANHO_TORNEIO, funcao)

            filho1, filho2, _ = crossover(pai1, pai2, TAXA_CROSSOVER)
            filho1 = mutacao(filho1, TAXA_MUTACAO)
            filho2 = mutacao(filho2, TAXA_MUTACAO)

            nova_populacao.append(filho1)
            if len(nova_populacao) < TAMANHO_POPULACAO:
                nova_populacao.append(filho2)

        populacao = nova_populacao

    melhor_final = min(populacao, key=lambda x: fitness(x, funcao))
    return melhor_final, historico_melhor, historico_media
