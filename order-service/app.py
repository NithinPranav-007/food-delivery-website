from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from bson.objectid import ObjectId
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

# MongoDB connection
MONGODB_URI = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/food_delivery')
client = MongoClient(MONGODB_URI)
db = client.food_delivery
orders_collection = db.orders

@app.route('/orders', methods=['GET'])
def get_orders():
    try:
        orders = list(orders_collection.find())
        # Convert ObjectId to string for JSON serialization
        for order in orders:
            order['_id'] = str(order['_id'])
        return jsonify(orders)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/orders', methods=['POST'])
def create_order():
    try:
        order_data = request.get_json()
        order_data['createdAt'] = datetime.utcnow()
        result = orders_collection.insert_one(order_data)
        order_data['_id'] = str(result.inserted_id)
        print(f"Order created: {order_data}")
        return jsonify(order_data), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)