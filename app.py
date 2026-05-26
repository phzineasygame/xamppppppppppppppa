pip install flask from Flask, render_template

@app.route(/)
def index():
    return render_template("index.html")

@app.route(/)
def sobre():
    return render_template("sobre.html")

@app.route(/)
def conteudo():
    return render_template("conteudo.html")