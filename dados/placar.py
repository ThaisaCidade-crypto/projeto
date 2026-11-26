class Placar:
    def __init__(self, jogador=0, computador=0):
        self.jogador = jogador
        self.computador = computador

    def adicionar_ponto_jogador(self):
        self.jogador += 1

    def adicionar_ponto_computador(self):
        self.computador += 1

    def verificar_fim_jogo(self):
        return self.jogador >= 5 or self.computador >= 5

    def salvar(self):
        return {
            "jogador": self.jogador,
            "computador": self.computador
        }