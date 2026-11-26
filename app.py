from flask import Flask, render_template, request, session

from controller.controller import Controller
from dados.placar import Placar

app = Flask(__name__)

app.secret_key = "chave-secreta-do-jogo"

controller = Controller()


@app.route("/", methods=["GET", "POST"])
def inicio():

    dados = session.get("placar", {})

    placar = Placar(
        dados.get("jogador", 0),
        dados.get("computador", 0)
    )

    jogador = ""
    computador = ""
    resultado = "Escolha uma opção para começar a jogar!"

    if request.method == "POST":

        jogador = request.form.get("jogada", "")

        resultado, computador = controller.jogar(
            jogador,
            placar
        )

        if placar.jogador >= 5 or placar.computador >= 5:
            session.pop("placar", None)
        else:
            session["placar"] = placar.salvar()

    return render_template(
        "index.html",
        score_jogador=placar.jogador,
        score_computador=placar.computador,
        jogador=jogador,
        computador=computador,
        resultado=resultado
    )


if __name__ == "__main__":
    app.run(debug=True)
