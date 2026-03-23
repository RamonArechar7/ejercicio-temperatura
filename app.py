from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/convertir-temperatura', methods=['POST'])
def convertir_temperatura():
    datos = request.get_json()

    # Validaciones básicas
    if not datos:
        return jsonify({"error": "No se recibieron datos JSON"}), 400

    if 'valor' not in datos or 'escala' not in datos:
        return jsonify({"error": "Se requieren los campos 'valor' y 'escala'"}), 400

    valor = datos['valor']
    escala = datos['escala'].strip().upper()

    if not isinstance(valor, (int, float)):
        return jsonify({"error": "El campo 'valor' debe ser un número"}), 400

    if escala not in ('C', 'F'):
        return jsonify({"error": "El campo 'escala' debe ser 'C' (Celsius) o 'F' (Fahrenheit)"}), 400

    if escala == 'C':
        # Celsius → Fahrenheit
        resultado = (valor * 9 / 5) + 32
        escala_origen = "Celsius"
        escala_destino = "Fahrenheit"
        simbolo_origen = "°C"
        simbolo_destino = "°F"
    else:
        # Fahrenheit → Celsius
        resultado = (valor - 32) * 5 / 9
        escala_origen = "Fahrenheit"
        escala_destino = "Celsius"
        simbolo_origen = "°F"
        simbolo_destino = "°C"

    respuesta = {
        "valor_original": valor,
        "escala_origen": escala_origen,
        "valor_convertido": round(resultado, 2),
        "escala_destino": escala_destino,
        "mensaje": f"{valor}{simbolo_origen} equivale a {round(resultado, 2)}{simbolo_destino}"
    }

    return jsonify(respuesta), 200


if __name__ == '__main__':
    app.run(debug=True)
