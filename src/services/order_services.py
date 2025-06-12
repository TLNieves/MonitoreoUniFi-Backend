from src.models import Order, Device, OrderItem, Item, db
from datetime import datetime

from src.services import DeviceService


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
    def get_order_items(order_id):
        # Verificar si la orden existe
        order = Order.query.get(order_id)
        if not order:
            return None

        # Obtener los items asociados a la orden usando la tabla intermedia
        items = Item.query.join(OrderItem).filter(OrderItem.order_id == order_id).all()

        return [
            {
                "id": item.id,
                "item_name": item.item_name,
                "item_position_x": item.item_position_x,
                "item_position_y": item.item_position_y
            }
            for item in items
        ]

    @staticmethod
    def get_order_devices(order_id):
        # Obtener la orden
        order = Order.query.get(order_id)
        if not order:
            return None

        # Obtener el device original de la orden para conseguir su mac_address
        original_device = Device.query.get(order.device_id)
        if not original_device:
            return None

        # Buscar todos los devices con la misma mac_address en el intervalo de tiempo
        devices = Device.query.filter(
            Device.mac_address == original_device.mac_address,
            Device.timestamp >= order.order_start,
            Device.timestamp <= order.order_end
        ).all()

        return [
            {
                "id": d.id,
                "mac_address": d.mac_address,
                "battery": d.battery,
                "user_id": d.user_id,
                "rssi": d.rssi,
                "timestamp": d.timestamp.isoformat() if d.timestamp else None,
                "radius": d.radius,
                "mac_ap": d.mac_ap,
                "ip_address": d.ip_address
            }
            for d in devices
        ]

    @staticmethod
    def add_items_to_order(order_id, item_ids):
        order = Order.query.get(order_id)
        if not order:
            return None

        # Crear las asociaciones order-item
        for item_id in item_ids:
            order_item = OrderItem(order_id=order_id, item_id=item_id)
            db.session.add(order_item)
        
        try:
            db.session.commit()
            return {
                "message": "Items added successfully to order",
                "order_id": order_id,
                "item_ids": item_ids
            }
        except Exception as e:
            db.session.rollback()
            return e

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

    @staticmethod
    def get_estimated_positions_for_order(order_id):
        order = Order.query.get(order_id)
        if not order:
            return None

        # Obtener la mac_address del dispositivo principal de la orden
        main_device = Device.query.get(order.device_id)
        if not main_device:
            return None

        mac = main_device.mac_address

        # Obtener todos los device_id con esa MAC
        device_ids = [
            d.id for d in Device.query
            .filter_by(mac_address=mac)
            .filter(Device.timestamp >= order.order_start)
            .filter(Device.timestamp <= order.order_end)
            .all()
        ]

        if not device_ids:
            return []

        # Llamar al servicio con todos esos device_ids
        return DeviceService.get_estimated_positions_for_multiple_devices(
            device_ids,
            start=order.order_start,
            end=order.order_end
        )