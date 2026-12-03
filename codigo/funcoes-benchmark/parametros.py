class Parametros:
    def __init__(self):
        self.tamanho_populacao = 6
        self.tamanho_cromossomo = 10
        self.num_geracoes = 30
        self.taxa_crossover = 0.80
        self.taxa_mutacao = 0.01
        self.tamanho_torneio = 2
        self.fitness_alvo = 0.0001
        self.geracoes_sem_melhoria = 15

    def mostrar_parametros_atuais(self):
        for nome, valor in vars(self).items():
            print(f"{nome}: {valor}")

    def validar(self, nome, valor):
        if nome in ("tamanho_populacao", "tamanho_cromossomo", "num_geracoes", "tamanho_torneio", "geracoes_sem_melhoria"):
            if type(valor) is not int:
                raise ValueError("O valor deve ser inteiro")
        if nome == "tamanho_populacao" and valor < 2:
            raise ValueError("A população deve ter pelo menos 2 indivíduos")
        if nome == "tamanho_cromossomo" and valor < 2:
            raise ValueError("O cromossomo deve ter pelo menos 2 bits por variável")
        if nome == "tamanho_cromossomo" and valor > 30:
            raise ValueError("Use no máximo 30 bits por variável")
        if nome == "num_geracoes" and valor < 1:
            raise ValueError("Use pelo menos uma geração")
        if nome == "geracoes_sem_melhoria" and valor < 0:
            raise ValueError("Use 0 para desativar ou um número positivo de gerações")
        if nome == "fitness_alvo" and (not 0 <= valor < float("inf")):
            raise ValueError("O fitness alvo deve ser maior ou igual a zero")
        if nome == "tamanho_torneio" and not 2 <= valor <= self.tamanho_populacao:
            raise ValueError("O torneio deve ter de 2 até o tamanho da população")
        if nome in ("taxa_crossover", "taxa_mutacao") and not 0 <= valor <= 1:
            raise ValueError("A taxa deve estar entre 0 e 1")
        if nome == "tamanho_populacao" and valor < self.tamanho_torneio:
            raise ValueError("A população não pode ser menor que o torneio")

    def modificar(self, nome, valor):
        self.validar(nome, valor)
        setattr(self, nome, valor)
