from flask import Flask, request, jsonify

app = Flask(__name__)


#aqui calculamos el subtortal de la compra
@app.route('/calcular')
def calcular():
    
    cantidad = float(request.args.get('cantidad'))
    precio = float(request.args.get('precio'))

    subtotal = cantidad * precio

    return jsonify({'subtotal': subtotal})

app.run(host='0.0.0.0', port=5000)
