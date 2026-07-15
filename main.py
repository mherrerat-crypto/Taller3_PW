from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def saludo():
    return render_template("index.html")

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    promedio = None
    resultado = None

    if request.method == "POST":
        nota1 = float(request.form["nota1"])
        nota2 = float(request.form["nota2"])
        nota3 = float(request.form["nota3"])
        asistencia = float(request.form["asistencia"])


        promedio = round ((nota1 + nota2 + nota3) / 3,2)
        if promedio >= 40 and asistencia >= 75:
            resultado = "Aprobado"
        else:
            resultado = "Reprobado"


    return render_template(
        "ejercicio1.html",
    promedio = promedio,
    resultado = resultado, )


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():

    cantidad1 = None
    cantidad2 = None
    cantidad3 = None
    resultado = None
    letras = None

    if request.method == "POST":
        nombre1 = request.form["nombre1"]
        cantidad1 = len(nombre1)

        nombre2 = request.form["nombre2"]
        cantidad2 = len(nombre2)

        nombre3 = request.form["nombre3"]
        cantidad3 = len(nombre3)

        if cantidad1 > cantidad2 and cantidad1 > cantidad3:
            resultado = nombre1
            letras = cantidad1
        elif cantidad2 > cantidad1 and cantidad2 > cantidad3:
            resultado = nombre2
            letras = cantidad2
        else:
            resultado = nombre3
            letras = cantidad3

    return render_template(
    "ejercicio2.html",
        cantidad1 = cantidad1,
        cantidad2 = cantidad2,
        cantidad3 = cantidad3,
        resultado = resultado,
        letras = letras,
    )


if __name__ == "__main__":
    app.run(debug=True)