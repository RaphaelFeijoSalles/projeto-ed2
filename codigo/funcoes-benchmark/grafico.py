import numpy as np
import matplotlib.pyplot as plt
from funcoes import Funcao, FUNCOES, decodificar, fitness


def mostrar_graficos(melhor, historico_melhor, historico_media, funcao, mostrar_historico=True, mostrar_grafico=True):
    if not mostrar_historico and not mostrar_grafico:
        return

    quantidade = int(mostrar_historico) + int(mostrar_grafico)
    figura, eixos = plt.subplots(1, quantidade, figsize=(7 * quantidade, 5))
    if quantidade == 1:
        eixos = [eixos]

    indice = 0
    nome = funcao.value.capitalize()
    if mostrar_historico:
        eixo = eixos[indice]
        eixo.plot(historico_melhor, label="Melhor fitness")
        eixo.plot(historico_media, label="Fitness médio")
        eixo.set_title(f"{nome} - Evolução do fitness")
        eixo.set_xlabel("Geração")
        eixo.set_ylabel("Fitness")
        eixo.grid(True, alpha=0.3)
        eixo.legend()
        indice += 1

    if mostrar_grafico:
        eixo = eixos[indice]
        intervalo = FUNCOES[funcao][1]
        valores = decodificar(melhor, funcao)
        if funcao == Funcao.ROSENBROCK:
            x = np.linspace(intervalo[0], intervalo[1], 130)
            y = np.linspace(intervalo[0], intervalo[1], 130)
            xx, yy = np.meshgrid(x, y)
            zz = 100*(yy - xx**2)**2 + (1 - xx)**2
            contorno = eixo.contourf(xx, yy, np.log1p(zz), levels=30)
            figura.colorbar(contorno, ax=eixo, label="log(1 + fitness)")
            eixo.scatter(1, 1, color="red", label="Ótimo (1, 1)")
            eixo.scatter(valores[0], valores[1], color="white", edgecolors="black", label="Melhor do AG")
            eixo.set_xlabel("x1")
            eixo.set_ylabel("x2")
        else:
            x = np.linspace(intervalo[0], intervalo[1], 500)
            y = [FUNCOES[funcao][0](numero) for numero in x]
            eixo.plot(x, y, label=nome)
            eixo.scatter(0, 0, color="red", label="Ótimo (0, 0)")
            eixo.scatter(valores[0], fitness(melhor, funcao), color="green", label="Melhor do AG")
            eixo.set_xlabel("x")
            eixo.set_ylabel("Fitness")
        eixo.set_title(f"{nome} - Resultado do algoritmo genético")
        eixo.grid(True, alpha=0.3)
        eixo.legend()

    figura.suptitle(f"Laboratório de otimização - {nome}")
    figura.tight_layout()
    plt.show()
