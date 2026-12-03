from math import cos, pi
from enum import Enum


class Funcao(Enum):
    SPHERE = "sphere"
    ROSENBROCK = "rosenbrock"
    RASTRIGIN = "rastrigin"


def binario_para_real(bits, limite_inferior, limite_superior):
    decimal = int("".join(str(bit) for bit in bits), 2)
    return limite_inferior + decimal / (2**len(bits) - 1) * (limite_superior - limite_inferior)


def sphere(x):
    return x**2


def rastrigin(x):
    return 10 + x**2 - 10 * cos(2*pi*x)


def rosenbrock(x1, x2):
    return 100*(x2 - x1**2)**2 + (1 - x1)**2


FUNCOES = {
    Funcao.SPHERE: (sphere, (-5, 5), 1),
    Funcao.RASTRIGIN: (rastrigin, (-5, 5), 1),
    Funcao.ROSENBROCK: (rosenbrock, (-2, 2), 2),
}


def quantidade_variaveis(funcao):
    return FUNCOES[funcao][2]


def decodificar(individuo, funcao):
    quantidade = quantidade_variaveis(funcao)
    tamanho = len(individuo) // quantidade
    intervalo = FUNCOES[funcao][1]
    valores = []
    for indice in range(quantidade):
        inicio = indice * tamanho
        valores.append(binario_para_real(individuo[inicio:inicio + tamanho], *intervalo))
    return valores


def fitness(individuo, funcao=Funcao.SPHERE):
    valores = decodificar(individuo, funcao)
    return FUNCOES[funcao][0](*valores)
