import random

class Jogo:
    def __init__(self):
        self.opcoes = ["pedra", "papel", "tesoura"]

    def sortear_computador(self):
        return random.choice(self.opcoes)

    def verificar_vencedor(self, jogador, computador):
        if jogador == computador:
            return "Empate!"

        elif (
            (jogador == "pedra" and computador == "tesoura") or
            (jogador == "papel" and computador == "pedra") or
            (jogador == "tesoura" and computador == "papel")
        ):
            return "Você venceu!"
        else:
            return "O computador venceu!"