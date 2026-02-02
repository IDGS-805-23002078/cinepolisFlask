from flask import Flask, render_template, request

app = Flask(__name__)

def calcular_pago(boletos, tarjeta):
    precio = 12
    subtotal = boletos * precio

    descuento = 0

    if 3 <= boletos <= 5:
        descuento += 0.10
    elif boletos > 5:
        descuento += 0.15

    if tarjeta == "si":
        descuento += 0.10

    total = subtotal - (subtotal * descuento)
    return round(total, 2)


@app.route("/", methods=["GET", "POST"])
def index():
    total = None

    if request.method == "POST":
        nombre = request.form["nombre"]
        boletos = int(request.form["boletos"])
        tarjeta = request.form["tarjeta"]

        if boletos > 7:
            boletos = 7

        total = calcular_pago(boletos, tarjeta)

    return render_template("index.html", total=total)


if __name__ == "__main__":
    app.run(debug=True)
