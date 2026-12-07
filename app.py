from flask import Flask, jsonify, render_template, request
from sudoku import OFICIAL, resolver

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024


@app.get("/")
def inicio():
    return render_template("index.html", exemplo=OFICIAL)


@app.post("/resolver")
def resolver_grade():
    tabuleiro = request.get_json(silent=True)
    try:
        solucao = resolver(tabuleiro)
    except ValueError as erro:
        return jsonify(estado="invalido", mensagem=str(erro)), 400
    if solucao is None:
        return jsonify(estado="insatisfativel")
    return jsonify(estado="solucionado", solucao=solucao)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
