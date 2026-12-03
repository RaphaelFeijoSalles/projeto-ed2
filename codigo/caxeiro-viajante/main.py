import math
import random
from pathlib import Path

CAMINHO_BASE = Path(__file__).parent / "bases"

baseA = CAMINHO_BASE/"eil51.tsp"
baseB = CAMINHO_BASE/"a280.tsp"
baseC = CAMINHO_BASE/"berlin52.tsp"
baseD = CAMINHO_BASE/"eil101.tsp"
baseE = CAMINHO_BASE/"kroA100.tsp"

#melhores fitness para cada base, essa é a meta das mutações
melhorFitA = 426
melhorFitB = 2579
melhorFitC = 7542
melhorFitD = 629
melhorFitE = 21282

#para evitar estagnar
maximoExecucoesA = 300
maximoExecucoesB = 80
maximoExecucoesC = 250
maximoExecucoesD = 250
maximoExecucoesE = 250


#funções que NÃO preciso chamar na main -----------------------------------------------------------------------------

def calcularDistancia(cidade1, cidade2): #fitness
    x1 = cidade1[1]
    x2 = cidade2[1]

    y1 = cidade1[2]
    y2 = cidade2[2]

    dx = x1 - x2
    dy = y1 - y2

    distancia = (math.sqrt(dx**2 + dy**2) ) + 0.5
    return int(distancia)

def calcularFitness(rota):
        fit = 0
        
        for j in range(len(rota) - 1):
            f = calcularDistancia(rota[j], rota[j+1])
            fit += f

        #somando o ultima da lista com o primeiro (volta ao ponto inicial)
        f = calcularDistancia(rota[0], rota[-1])
        fit += f

        return fit

def torneio(populacaoRotas,populacaoFitness):

    #sorteia 3 posicoes aletorias da populacao rotas
    posicoes = random.sample(range(len(populacaoRotas)), 3)

    posicaofit = posicoes[0]
    #associa o primeira posicao sorteada ao fit (as duas listas são interligadas pelos indices)
    menorFit = populacaoFitness[posicoes[0]]
    for f in posicoes:
        if populacaoFitness[f] < menorFit:
            menorFit = populacaoFitness[f]
            posicaofit = f

    return populacaoRotas[posicaofit]

def crossover(rota):
    posicao = random.randrange(len(rota) - 3)
    return posicao

def taxaCrossover():  #função para saber se a mutabilidade será aplicada ou se o filho sera igual a um dos pais
    taxa = 0.90   #defini uma taxa fixa
    sorteio = random.uniform(0,1) #sorteia numero decimal entre 0 e 1
    if sorteio >= taxa:
        return False
    return True

def mutacao(rota, taxa=0.2):          # 0.2 = 20% de chance
    if random.random() < taxa:        # sorteia 0 a 1; se for menor que a taxa, muta
        i, j = sorted(random.sample(range(len(rota)), 2))
        rota[i:j+1] = rota[i:j+1][::-1]   # inverte o trecho entre i e j
    return rota

#funções que PRECISO chamar na main -----------------------------------------------------------------------------

def gravarCidades(arquivoCidade):
    lendoArquivo = False
    listaCidades = []
    with open (arquivoCidade, "r") as arquivo:
        for linha in arquivo:
            if linha == "NODE_COORD_SECTION\n":
                lendoArquivo = True
                pass

            elif linha == "EOF\n":
                break
            
            elif lendoArquivo == True:
                linha = linha.split()
                cidade1 = (int(linha[0]), float(linha[1]), float(linha[2]))
                listaCidades.append(cidade1)

        return listaCidades


def calcularRotas(listaCidades, populacaoRotas, populacaoFitness):
    #repete o processo 100 vezes para criar 100 rotas diferentes    
    for i in range(100):
        #embaralha a listacidades criando uma rota automaticamente
        rota = listaCidades.copy()
        random.shuffle(rota)

        fit = calcularFitness(rota)
        populacaoRotas.append(rota)
        populacaoFitness.append(fit)

    return populacaoRotas, populacaoFitness

def elitismo(populacaoRotas, populacaoFitness):
    #ordena as listas em ordem crescente com base no fitness, e rota é organizado junto para não perder a conexão c/ os indices
    ordFitRotas = sorted(zip(populacaoFitness, populacaoRotas))
    novoFitness, novaPopulacao = zip(*ordFitRotas)
    elite = novaPopulacao[:6]
    fit = novoFitness[:6]
    return elite, fit

def ordenarPopulacao(poulacao, fitness):
    ordFitRotas = sorted(zip(fitness, poulacao))
    nFitness, nPopulacao = zip(*ordFitRotas[7:30])
    return nPopulacao, nFitness


def gerarFilho(populacaoRotas, populacaoFitness, populacaoElite, fitnessElite):
    rotaPai = torneio(populacaoRotas, populacaoFitness)
    rotaMae = torneio(populacaoElite, fitnessElite)
    mutabilidade = taxaCrossover()

    if mutabilidade == False:
        filho = list(rotaPai)

    else:
        r = random.randrange(1,len(rotaPai)-5)
        genePai = crossover(rotaPai)
        g = genePai + r

        filho = []

        for i in range(len(rotaMae)):
            if i == genePai:
                filho += rotaPai[genePai: g]

            if rotaMae[i] not in rotaPai[genePai: g]:
                filho.append(rotaMae[i])

    filho = mutacao(filho)
    assert len(filho) == len(rotaMae), "filho com tamanho errado"
    assert len(set(filho)) == len(filho), "filho com cidade repetida"
    return filho

#----------------------------------------------------------------------------------------------------------------------

def main(base, melhorFitness, maxExecucoes):
    #criação de variaveis necesarias
    execucoes = 0           #a contagem de execuções será necessaria para identificar se a mutação estagnou
    populacaoFitness = []       
    populacaoRotas = []
    novaPopulacao = []              #populacao que será gerada no laço while
    novoFitness = []

    #base inicial
    rota = gravarCidades(base)      #rota base para popular a populacaoRotas
    populacaoRotas, populacaoFitness = calcularRotas(rota, populacaoRotas, populacaoFitness)
    rotasElite, fitElite = elitismo(populacaoRotas, populacaoFitness) 

    #VERIFICAR SE ESTA ESTAGNADO --------------
    fitDestaque = fitElite[0]
    contador = 0
    #-------------------------------------

    while True:
        execucoes += 1
        novaPopulacao.extend(rotasElite)
        novoFitness.extend(fitElite)
        
        if melhorFitness in fitElite:
            return execucoes, rotasElite[0], fitElite[0]
        
        elif contador > maxExecucoes:
            print("Execução Finalizada por estagnação!")
            return execucoes, rotasElite[0], fitElite[0]
        rotasAntigas, fitnessAntigo = ordenarPopulacao(populacaoRotas, populacaoFitness)
        for i in range(94):
            filho = gerarFilho(rotasAntigas, fitnessAntigo, rotasElite, fitElite)
            fitness = calcularFitness(filho)
            novoFitness.append(fitness)
            novaPopulacao.append(filho)

        #FIM GERAÇÃO ATUAL ---- ATUALIZAÇÃO DE DADOS PARA A PRÓXIMA GERAÇÃO

        rotasElite, fitElite = elitismo(novaPopulacao, novoFitness)
        populacaoRotas = novaPopulacao
        populacaoFitness = novoFitness
        novaPopulacao = []             
        novoFitness = []

        fitDestaque2 = fitElite[0]
        if fitDestaque2 < fitDestaque:
            contador = 0
            fitDestaque = fitDestaque2

        else:
            fitDestaque = fitDestaque2
            contador += 1
        
print("Rodando Base A....")
exA, eliteA, fitA = main(baseA, melhorFitA, maximoExecucoesA)
print("Rodando Base B....")
exB, eliteB, fitB = main(baseB, melhorFitB, maximoExecucoesB)
print("Rodando Base C....")
exC, eliteC, fitC = main(baseC, melhorFitC, maximoExecucoesC)
print("Rodando Base D....")
exD, eliteD, fitD = main(baseD, melhorFitD, maximoExecucoesD)
print("Rodando Base E....")
exE, eliteE, fitE = main(baseE, melhorFitE, maximoExecucoesE)

print("* BASES EUCLIDIANAS *")

print("Base eil51 (A) ---------------------")
print("Melhor fitness esperado: ", melhorFitA)
print("Melhor fitness Alcançado: ", fitA)
print("Número de execuções: ", exA)
# print("Melhor rota: ", eliteA)
print("--------------------------------------")

print("Base a280 (B) ---------------------")
print("Melhor fitness esperado: ", melhorFitB)
print("Melhor fitness Alcançado: ", fitB)
print("Número de execuções: ", exB)
# print("Melhor rota: ", eliteB)
print("--------------------------------------")

print("Base berlin52 (C) ---------------------")
print("Melhor fitness esperado: ", melhorFitC)
print("Melhor fitness Alcançado: ", fitC)
print("Número de execuções: ", exC)
# print("Melhor rota: ", eliteC)
print("--------------------------------------")

print("Base eil101 (D) ---------------------")
print("Melhor fitness esperado: ", melhorFitD)
print("Melhor fitness Alcançado: ", fitD)
print("Número de execuções: ", exD)
# print("Melhor rota: ", eliteD)
print("--------------------------------------")

print("Base kroA100 (E) ---------------------")
print("Melhor fitness esperado: ", melhorFitE)
print("Melhor fitness Alcançado: ", fitE)
print("Número de execuções: ", exE)
# print("Melhor rota: ", eliteE)
print("--------------------------------------")












        

    
    
        



