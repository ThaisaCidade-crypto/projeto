from model.jogo import Jogo


class Controller:

    def __init__(self):
        self.jogo = Jogo()

    def jogar(self, jogador, placar):
        resultado = "Escolha uma opção para começar a jogar!"
        computador = ""

        if placar.verificar_fim_jogo():
            if placar.jogador >= 5:
                resultado = "Você venceu o jogo!"
            else:
                resultado = "O computador venceu o jogo!"

            return resultado, computador

        jogador = jogador.strip().lower()

        if jogador not in self.jogo.opcoes:
            return "Jogada inválida! Tente novamente.", computador

        computador = self.jogo.sortear_computador()

        resultado = self.jogo.verificar_vencedor(
            jogador,
            computador
        )

        if resultado == "Você venceu!":
            placar.adicionar_ponto_jogador()

        elif resultado == "O computador venceu!":
            placar.adicionar_ponto_computador()

        if placar.jogador >= 5:
            resultado = "Você venceu o jogo!"
        elif placar.computador >= 5:
            resultado = "O computador venceu o jogo!"

        return resultado, computador