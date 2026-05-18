import json
import os
from datetime import datetime

class OrderSystem:
    def __init__(self, filename="orders.json"):
        self.filename = filename
        if not os.path.exists(self.filename):
            with open(self.filename, 'w') as f:
                json.dump({}, f)

    def get_all_orders(self):
        try:
            with open(self.filename, 'r') as f:
                return json.load(f)
        except:
            return {}

    def add_order(self, email, items, total, order_type="ATK"):
        orders = self.get_all_orders()
        order_id = f"ORD-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        orders[order_id] = {
            "user_email": email,
            "items": items,
            "total_price": total,
            "type": order_type,
            "status": "Diproses",
            "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        with open(self.filename, 'w') as f:
            json.dump(orders, f, indent=4)
        return order_id