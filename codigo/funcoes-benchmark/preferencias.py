class Preferencias:
    def __init__(self):
        self.mostrar_populacao = True
        self.mostrar_grafico = True
        self.mostrar_geracoes = False
        self.mostrar_historico = False

    def alternar(self, nome):
        setattr(self, nome, not getattr(self, nome))
        return getattr(self, nome)
