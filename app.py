from flask import Flask, render_template

app = Flask(__name__)

CURSOS = [
    "Estructuras de control en Python",
    "Programación orientada a objetos",
    "Análisis de datos en Python",
]


@app.route("/")
def home():
    return render_template("home.html", cursos=CURSOS)


@app.route("/about/")
def about():
    return render_template("about.html")


@app.route("/contacto/")
def contacto():
    return render_template("contacto.html")


@app.route("/hola/<nombre>/")
def saludo(nombre):
    return render_template("saludo.html", nombre=nombre)


@app.errorhandler(404)
def pagina_no_encontrada(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    # Solo para desarrollo. En un servidor real se usa gunicorn.
    app.run(debug=True)
