from flask import Flask, jsonify, request
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

# ─── Market Prices ─────────────────────────────
@app.route('/api/prices', methods=['GET'])
def get_prices():
    prices = {
        "Tomato":  {"price": 30, "unit": "kg"},
        "Banana":  {"price": 40, "unit": "kg"},
        "Onion":   {"price": 25, "unit": "kg"},
        "Rice":    {"price": 50, "unit": "kg"},
        "Coconut": {"price": 15, "unit": "piece"}
    }
    return jsonify(prices)

# ─── Government Schemes ────────────────────────
@app.route('/api/schemes', methods=['GET'])
def get_schemes():
    schemes = [
        {
            "name": "Crop Insurance",
            "description": "Protect your crops from natural disasters",
            "link": "https://pmfby.gov.in"
        },
        {
            "name": "Farm Subsidy",
            "description": "Get subsidy on seeds and fertilizers",
            "link": "https://agricoop.nic.in"
        },
        {
            "name": "Agricultural Loan",
            "description": "Low interest loans for farmers",
            "link": "https://www.nabard.org"
        }
    ]
    return jsonify(schemes)

# ─── Sell Crop ─────────────────────────────────
crops_for_sale = []

@app.route('/api/sell', methods=['POST'])
def sell_crop():
    data = request.json
    crops_for_sale.append(data)
    return jsonify({"message": "Crop listed successfully!", "data": data})

# ─── Buy Crop (View Listings) ──────────────────
@app.route('/api/buy', methods=['GET'])
def buy_crop():
    return jsonify(crops_for_sale)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
