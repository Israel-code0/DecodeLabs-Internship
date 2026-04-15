from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/products', methods=['GET'])
def get_products():
    data = {
        "status": "success",
        "products": [
            {"id": 1, "name": "Laptop", "price": 500},
            {"id": 2, "name": "Phone", "price": 300}
        ]
    }
    return jsonify(data)

@app.route('/products', methods=['POST'])
def add_product():
    body = request.get_json()

    product = {
        "id": body.get("id"),
        "name": body.get("name"),
        "price": body.get("price")
    }

    return jsonify({
        "status": "success",
        "message": "Product received",
        "data": product
    }), 201

if __name__ == '__main__':
    app.run(debug=True, port=3000)