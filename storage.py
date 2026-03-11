import json
import os

DB_FILE = "db.json"

def save_order(order_data):
    data = []

    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            data = json.load(f)

    data.append(order_data)

    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

def load_orders():
    if not os.path.exists(DB_FILE):
        return []

    with open(DB_FILE, "r") as f:
        return json.load(f)
    