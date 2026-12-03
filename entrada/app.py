from flask import Flask, request, jsonify
import requests

app = Flask(__name__)



#edpoint para calcular el subtotl

@app.route('/pedido')
def pedido():
    cantidad = float(request.args.get('cantidad'))
    precio = float(request.args.get('precio'))
#tiempode espera de 10 segundos para la respuesta del procesasdor
    respuesta = requests.get('http://procesador:5000/calcular',params={'cantidad': cantidad, 'precio': precio}, timeout=10)

    return jsonify(respuesta.json()), respuesta.status_code


app.run(host='0.0.0.0', port=5000)
