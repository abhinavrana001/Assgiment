from flask import Flask, request, jsonify

app = Flask(__name__)

orders = []

@app.route('/create-order', methods=['POST'])
def create_order():
    data = request.json
    total = 0

    for item in data['items']:
        total += item['price'] * item['qty']

    total = total + (total * 0.05)

    order = {
        "vendor": data['vendor'],
        "total": total
    }

    orders.append(order)
    return jsonify(order)

app.run(debug=True)