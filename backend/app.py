from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

products = [
    {"id": 1, "name": "Mechanical Keyboard", "price": 4500, "category": "Electronics"},
    {"id": 2, "name": "Wireless Mouse", "price": 1200, "category": "Accessories"},
    {"id": 3, "name": "27-inch 4K Monitor", "price": 24000, "category": "Electronics"},
    {"id": 4, "name": "USB-C Hub", "price": 1800, "category": "Accessories"}
]

@app.route('/api/products', methods=['GET'])
def get_products():
    return jsonify(products)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
