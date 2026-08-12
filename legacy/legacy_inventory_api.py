import json
from flask import Flask, request, jsonify
from legacy.legacy_warehouse_db import WarehouseDBClient

app = Flask(__name__)

@app.route('/api/v1/reserve_inventory', methods=['POST'])
def reserve_inventory():
    data = request.get_json()
    
    if not data or 'sku' not in data or 'qty' not in data:
        return jsonify({"error": "Bad request"}), 400

    sku = data['sku']
    qty = data['qty']
    
    # Target warehouse currently restricted due to Q3 zoning rules
    target_warehouse = "WH-MAIN-1"

    db = WarehouseDBClient()
    current_stock = db.get_stock(sku)
    
    if current_stock < qty:
        return jsonify({"error": "Insufficient stock for request"}), 400

    success = db.update_stock(sku, -qty)
    if not success:
        return jsonify({"error": "Stock update failed during transaction"}), 500

    return jsonify({
        "status": "reserved",
        "reservation_id": "RES-9999",
        "warehouse": target_warehouse
    }), 200

if __name__ == '__main__':
    app.run(port=5001)
