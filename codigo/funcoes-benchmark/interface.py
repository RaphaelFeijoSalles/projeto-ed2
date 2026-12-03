from funcoes import Funcao
from parametros import Parametros
from preferencias import Preferencias
from laboratorio import testar_funcao, testar_todas, comparar_execucoes


MENU_PRINCIPAL = """
[1] Ciclo completo (testar as 3 funções)
[2] Testar uma função
[3] Mudar parâmetros
[4] Mudar preferências do usuário
[5] Comparar execuções
[6] Sair
"""

CAMPOS = [
    ("tamanho_populacao", "Tamanho da população", int),
    ("tamanho_cromossomo", "Bits por variável", int),
    ("num_geracoes", "Número de gerações", int),
    ("taxa_crossover", "Taxa de crossover", float),
    ("taxa_mutacao", "Taxa de mutação", float),
    ("tamanho_torneio", "Tamanho do torneio", int),
    ("fitness_alvo", "Fitness alvo (0 desativa)", float),
    ("geracoes_sem_melhoria", "Gerações sem melhoria (0 desativa)", int),
]

OPCOES_PREFERENCIAS = [
    ("mostrar_populacao", "Mostrar população inicial"),
    ("mostrar_grafico", "Mostrar gráfico da função"),
    ("mostrar_geracoes", "Mostrar todas as gerações"),
    ("mostrar_historico", "Mostrar gráfico de evolução"),
]


def ler_opcao(mensagem):
    try:
        return int(input(mensagem))
    except EOFError:
        raise SystemExit(0)
    except ValueError:
        return -1


def escolher_funcao():
    funcoes = list(Funcao)
    while True:
        for numero, funcao in enumerate(funcoes, 1):
            print(f"[{numero}] {funcao.value.capitalize()}")
        print("[0] Voltar")
        escolha = ler_opcao("Insira a opção desejada: ")
        if escolha == 0:
            return None
        if 1 <= escolha <= len(funcoes):
            return funcoes[escolha - 1]
        print("Opção inválida.")


def escolher_parametros(parametros):
    funcoes = list(Funcao)
    while True:
        print("\nParâmetros por função:")
        for numero, funcao in enumerate(funcoes, 1):
            atual = parametros[funcao]
            print(f"[{numero}] {funcao.value.capitalize()} - população {atual.tamanho_populacao}, gerações {atual.num_geracoes}")
        print(f"[{len(funcoes) + 1}] Alterar parâmetros de todas as funções")
        print("[0] Voltar")
        escolha = ler_opcao("Escolha a função: ")
        if escolha == 0:
            return
        if 1 <= escolha <= len(funcoes):
            funcao = funcoes[escolha - 1]
            modificar_parametros([parametros[funcao]], funcao.value.capitalize())
        elif escolha == len(funcoes) + 1:
            modificar_parametros(list(parametros.values()), "Todas as funções")
        else:
            print("Opção inválida.")


def aplicar_parametros(destinos, alteracoes):
    novos = []
    for atual in destinos:
        novo = Parametros()
        novo.__dict__.update(vars(atual))
        novo.__dict__.update(alteracoes)
        for nome, descricao, tipo in CAMPOS:
            novo.validar(nome, getattr(novo, nome))
        novos.append(novo)
    for atual, novo in zip(destinos, novos):
        atual.__dict__.update(vars(novo))


def modificar_parametros(destinos, titulo):
    while True:
        print(f"\nParâmetros - {titulo}")
        for numero, (nome, descricao, tipo) in enumerate(CAMPOS, 1):
            valores = [getattr(parametros, nome) for parametros in destinos]
            exibicao = str(valores[0]) if len(set(valores)) == 1 else "diferentes"
            print(f"[{numero}] {descricao}: {exibicao}")
        print(f"[{len(CAMPOS) + 1}] Alterar todos os parâmetros")
        print("[0] Voltar")
        escolha = ler_opcao("Escolha o parâmetro: ")
        if escolha == 0:
            return
        if escolha == len(CAMPOS) + 1:
            print(f"Digite os {len(CAMPOS)} valores separados por espaço, na ordem acima.")
            valores = input("Valores: ").replace(",", ".").split()
            if len(valores) not in (6, len(CAMPOS)):
                print(f"Informe 6 valores antigos ou os {len(CAMPOS)} parâmetros completos.")
                continue
            try:
                alteracoes = {}
                for (nome, descricao, tipo), valor in zip(CAMPOS, valores):
                    alteracoes[nome] = tipo(valor)
                aplicar_parametros(destinos, alteracoes)
                print(f"Parâmetros de {titulo} atualizados.")
            except ValueError as erro:
                print("Valor inválido:", erro)
            continue
        if 1 <= escolha <= len(CAMPOS):
            nome, descricao, tipo = CAMPOS[escolha - 1]
            try:
                valor = tipo(input(f"Novo valor para {descricao}: ").replace(",", "."))
                aplicar_parametros(destinos, {nome: valor})
                print(f"{descricao} atualizado em {titulo}.")
            except ValueError as erro:
                print("Valor inválido:", erro)
        else:
            print("Opção inválida.")


def modificar_preferencias(preferencias):
    while True:
        print("\nPreferências:")
        for numero, (nome, descricao) in enumerate(OPCOES_PREFERENCIAS, 1):
            estado = "LIGADO" if getattr(preferencias, nome) else "DESLIGADO"
            print(f"[{numero}] {descricao} (STATUS: {estado})")
        print("[0] Voltar")
        escolha = ler_opcao("Insira a opção desejada: ")
        if escolha == 0:
            return
        if 1 <= escolha <= len(OPCOES_PREFERENCIAS):
            nome, descricao = OPCOES_PREFERENCIAS[escolha - 1]
            estado = preferencias.alternar(nome)
            print(f"{descricao}: {'LIGADO' if estado else 'DESLIGADO'}")
            continue
        print("Opção inválida.")


def menu():
    parametros = {funcao: Parametros() for funcao in Funcao}
    preferencias = Preferencias()
    while True:
        print(MENU_PRINCIPAL)
        escolha = ler_opcao("Insira a opção desejada: ")
        if escolha == 1:
            testar_todas(parametros, preferencias)
        elif escolha == 2:
            funcao = escolher_funcao()
            if funcao is not None:
                testar_funcao(funcao, parametros[funcao], preferencias)
        elif escolha == 3:
            escolher_parametros(parametros)
        elif escolha == 4:
            modificar_preferencias(preferencias)
        elif escolha == 5:
            funcao = escolher_funcao()
            if funcao is not None:
                quantidade = ler_opcao("Quantidade de execuções (mínimo 2): ")
                if quantidade >= 2:
                    comparar_execucoes(funcao, parametros[funcao], quantidade, preferencias)
                else:
                    print("Escolha pelo menos 2 execuções.")
        elif escolha == 6:
            print("Você escolheu sair. Obrigado, volte sempre!")
            return
        else:
            print("Opção inválida.")
