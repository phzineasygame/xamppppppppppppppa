from flask import Flask, render_template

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