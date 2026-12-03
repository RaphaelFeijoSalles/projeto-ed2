from funcoes import fitness, binario_para_real, Funcao, Parametros


from genetico import gerar_populacao, algoritmo_genetico, TAMANHO_POPULACAO, TAMANHO_CROMOSSOMO
from grafico import mostrar_grafico
from interface import mostrar_populacao
from parametros import Parametros

MENU_PRINCIPAL = """

*-----------------------------------------*
| [1] Ciclo completo (Testar as 3 funções)|
| [2] Testar uma função                   |
| [3] Mudar parâmetros                    |
| [4] Mudar preferências do usuário       |
| [5] Sair                                |
*-----------------------------------------*

"""

MENU_FUNCOES = """

*-----------------*
| [1] SPHERE      |
| [2] ROSENBROCK  |
| [3] RASTRIGIN   |
*-----------------*

"""


MENU_PARAMETROS="""

*------------------------*
| [1] TAMANHO_POPULACAO  |
| [2] TAMANHO_CROMOSSOMO |
| [3] NUM_GERACOES       |  
| [4] TAXA_CROSSOVER     |
| [5] TAXA_MUTACAO       |
| [6] TAMANHO_TORNEIO    |
*------------------------*

"""


MENU_PARAMETROS = """
deve constar no mesmo modelo dos outros:
mostrar a população criada ou não
mostrar o grafico ou não
mostrar todo o retorno do algoritmo genetico ou só o essencial:
(retorno: melhor_final, historico_melhor, historico_media)
mostrar aptidão ou fitness, formatando a saída final
e outros tipos de opções úteis que sem alterações grandes poderiam ser feitas

Os que são toggles devem ser explicito qual a situação do toggle, ex:
mostrar população (STATUS: LIGADO)
Se a pessoa clicar nessa opção vai desligar, confirmar que está desligado e voltar pro menu principal
"""


def mostrar_populacao(nome, populacao):
    print("\n", nome)
    for individuo in populacao:
        bits = "".join(str(bit) for bit in individuo)
        if nome == Funcao.ROSENBROCK:
            meio = len(individuo) // 2
            x1 = binario_para_real(individuo[:meio], -2, 2)
            x2 = binario_para_real(individuo[meio:], -2, 2)
            print(bits, "| x1 =", round(x1, 4), "| x2 =", round(x2, 4),
                  "| fitness =", round(fitness(individuo, Funcao.ROSENBROCK), 4))
        else:
            x = binario_para_real(individuo, -5, 5)
            fitnes_atual = round(fitness(individuo, Funcao.RASTRIGIN), 4) if nome == Funcao.RASTRIGIN else round(fitness(individuo, Funcao.SPHERE), 4)
            print(bits, "| x =", round(x, 4),
                  "| fitness =", fitnes_atual)

def testar_funcao(funcao):
    parametros = gerar_parametros()
    populacao = gerar_populacao(TAMANHO_POPULACAO, TAMANHO_CROMOSSOMO)
    melhor, historico_melhor, historico_media = algoritmo_genetico(populacao, funcao)
    print("\nMelhor solucao encontrada:", melhor)
    print("Aptidao final:", fitness(melhor, funcao))
    mostrar_grafico(melhor)

def testar_todas():
    testar_funcao(Funcao.SPHERE)
    testar_funcao(Funcao.RASTRIGIN)
    testar_funcao(Funcao.ROSENBROCK)

def escolher_funcao():
    while True:
        escolha = int(input("Insira a opção desejada: "))
        match(escolha):
            case(1):
                return Funcao.SPHERE
            case(2):
                return Funcao.RASTRIGIN
            case(3):
                return Funcao.ROSENBROCK
            case _:
                print("Opção inválida.")
        
def modificar_parametros():
    pass

def modificar_preferencias():
    pass


def menu():
    while True:
        print(MENU_PRINCIPAL)
        op = int(input("Insira a opção desejada: "))
        match(op):
            case(1):
                testar_todas()
            case(2):
                funcao = escolher_funcao()
                testar_funcao(funcao)
            case(3):
                funcao = escolher_funcao()
                modificar_parametros(funcao)
                
            case(4):
                modificar_preferencias()
            case(5):
                print("Você escolheu sair. Obrigado, volte sempre!")
                break
            case _:
                print("Opção inválida.")
            