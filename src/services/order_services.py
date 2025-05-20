from src.models import Order, db
from datetime import datetime

class OrderService:
    @staticmethod
    def get_all_orders():
        orders = Order.query.all()
        return [
            {
                "id": o.id,
                "device_id": o.device_id,
                "order_start": o.order_start.isoformat() if o.order_start else None,
                "order_end": o.order_end.isoformat() if o.order_end else None
            }
            for o in orders
        ]

    @staticmethod
    def get_order_by_id(order_id):
        o = Order.query.get(order_id)
        if o:
            return {
                "id": o.id,
                "device_id": o.device_id,
                "order_start": o.order_start.isoformat() if o.order_start else None,
                "order_end": o.order_end.isoformat() if o.order_end else None
            }
        return None

    @staticmethod
    def create_order(data):
        order = Order(
            device_id=data['device_id'],
            order_start=datetime.strptime(data['order_start'], "%Y-%m-%d") if data.get('order_start') else None,
            order_end=datetime.strptime(data['order_end'], "%Y-%m-%d") if data.get('order_end') else None
        )
        db.session.add(order)
        db.session.commit()
        return {
            "id": order.id,
            "device_id": order.device_id,
            "order_start": order.order_start.isoformat() if order.order_start else None,
            "order_end": order.order_end.isoformat() if order.order_end else None
        }

    @staticmethod
    def update_order(order_id, data):
        order = Order.query.get(order_id)
        if order:
            for key, value in data.items():
                if key in ['order_start', 'order_end'] and value:
                    setattr(order, key, datetime.strptime(value, "%Y-%m-%d"))
                else:
                    setattr(order, key, value)
            db.session.commit()
            return {
                "id": order.id,
                "device_id": order.device_id,
                "order_start": order.order_start.isoformat() if order.order_start else None,
                "order_end": order.order_end.isoformat() if order.order_end else None
            }
        return None

    @staticmethod
    def delete_order(order_id):
        order = Order.query.get(order_id)
        if order:
            db.session.delete(order)
            db.session.commit()
            return True
        return False
