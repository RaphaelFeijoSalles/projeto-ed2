import numpy as np
import matplotlib.pyplot as plt
from funcoes import Funcao, FUNCOES, decodificar, fitness


def mostrar_grafico(melhor, funcao, historico_melhor=None, historico_media=None):
    intervalo = FUNCOES[funcao][1]
    valores = decodificar(melhor, funcao)
    if funcao == Funcao.ROSENBROCK:
        x = np.linspace(intervalo[0], intervalo[1], 130)
        y = np.linspace(intervalo[0], intervalo[1], 130)
        xx, yy = np.meshgrid(x, y)
        zz = 100*(yy - xx**2)**2 + (1 - xx)**2
        plt.figure(figsize=(8, 5))
        plt.contourf(xx, yy, np.log1p(zz), levels=30)
        plt.colorbar(label="log(1 + fitness)")
        plt.scatter(1, 1, color="red", label="Ótimo (1, 1)")
        plt.scatter(valores[0], valores[1], color="white", edgecolors="black", label="Melhor do AG")
        plt.xlabel("x1")
        plt.ylabel("x2")
    else:
        x = np.linspace(intervalo[0], intervalo[1], 500)
        y = [FUNCOES[funcao][0](numero) for numero in x]
        plt.figure(figsize=(9, 5))
        plt.plot(x, y, label=funcao.value)
        plt.scatter(0, 0, color="red", label="Ótimo (0, 0)")
        plt.scatter(valores[0], fitness(melhor, funcao), color="green", label="Melhor do AG")
        plt.xlabel("x")
        plt.ylabel("fitness")
    plt.title(funcao.value.capitalize())
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()


def mostrar_evolucao(historico_melhor, historico_media, funcao):
    plt.figure(figsize=(9, 5))
    plt.plot(historico_melhor, label="Melhor fitness")
    plt.plot(historico_media, label="Fitness médio")
    plt.title("Evolução - " + funcao.value)
    plt.xlabel("Geração")
    plt.ylabel("Fitness")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
