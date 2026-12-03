class Parametros():
    tamanho_populacao = 6
    tamanho_cromossomo = 10
    num_geracoes = 30
    taxa_crossover = 0.8
    taxa_mutacao = 0.01
    tamanho_torneio = 2
    
    def mostrar_parametros_atuais(self):
        for parametro, valor in vars(self).items():
            print(f"{parametro} : {valor}")
    
    def modificar_todos(self):
        print("Escreva os parâmetros com um espaço entre cada na mesma ordem dos atuais.")
        self.mostrar_parametros_atuais()

        etapas = [
            ("Tamanho da população", int, lambda x: x > 0, self.modificar_tamanho_populacao),
            ("Tamanho do cromossomo", int, lambda x: x > 0, self.modificar_tamanho_cromossomo),
            ("Número de gerações", int, lambda x: x > 0, self.modificar_num_geracoes),
            ("Taxa de crossover", float, lambda x: 0 <= x <= 1, self.modificar_taxa_crossover),
            ("Taxa de mutação", float, lambda x: 0 <= x <= 1, self.modificar_taxa_mutacao),
            ("Tamanho do torneio", int, lambda x: x > 0, self.modificar_tamanho_torneio),
        ]

        while True:
            try:
                valores = input("Digite os 6 parâmetros: ").split()
                for valor, (nome, tipo, valido, funcao) in zip(valores, etapas, strict=True):
                    convertido = tipo(valor)
                    if not valido(convertido):
                        raise ValueError(f"{nome} fora do intervalo permitido.")
                    funcao(convertido)
                break
            except ValueError as erro:
                print(f"Entrada inválida ({erro}). Tente novamente.")
    
    def modificar_tamanho_populacao(self, tamanho_populacao):
        self.tamanho_populacao = tamanho_populacao
        
    def modificar_tamanho_cromossomo(self, tamanho_cromossomo):
        self.tamanho_cromossomo = tamanho_cromossomo
        
    def modificar_num_geracoes(self, num_geracoes):
        self.num_geracoes = num_geracoes
        
    def modificar_taxa_crossover(self, taxa_crossover):
        self.taxa_crossover = taxa_crossover
    
    def modificar_taxa_mutacao(self, taxa_mutacao):
        self.taxa_mutacao = taxa_mutacao
        
    def modificar_tamanho_torneio(self, tamanho_torneio):
        self.tamanho_torneio = tamanho_torneio