from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    aluno = {
        "nome": "Fumaça",
        "turma": "2° Ensino Médio Técnico"

    }
    professores = [
        {
            "nome": "Felipe Ishara",
            "materia": "Web II"
        },
        {
            "nome": "Mano Garbas",
            "materia": "Python"
        }
    ]
    return render_template("index.html", title="home", aluno=aluno, professores=professores)

@app.route("/boletim")
def boletim():
    return render_template("boletim.html", title="boletim")

@app.route("/sobre")
def sobre():
    return render_template("sobre.html", title="sobre mim")

@app.route("/validacao", methods=["GET", "POST"])
def validacao():
    nome = ""
    sobrenome = ""
    idade = ""
    pode_votar = None
    pode_dirigir = None

    if request.method == "POST":
        nome = request.form.get("nome", "")
        sobrenome = request.form.get("sobrenome", "")
        idade_texto = request.form.get("idade", "")

        try:
            idade = int(idade_texto)
        except (TypeError, ValueError):
            idade = idade_texto

        if isinstance(idade, int):
            pode_votar = idade >= 18
            pode_dirigir = idade >= 18

    return render_template(
        "validacao.html",
        title="Validação",
        nome=nome,
        sobrenome=sobrenome,
        idade=idade,
        pode_votar=pode_votar,
        pode_dirigir=pode_dirigir,
    )