from datetime import datetime

from src.models import Device, db


class DeviceService:
    @staticmethod
    def get_all_devices():
        devices = Device.query.all()
        return [
            {
                "id": d.id,
                "mac_address": d.mac_address,
                "battery": d.battery,
                "user_id": d.user_id,
                "rssi": d.rssi,
                "timestamp": d.timestamp.isoformat() if d.timestamp else None,
                "radius": d.radius,
                "mac_ap": d.mac_ap
            }
            for d in devices
        ]

    @staticmethod
    def create_device(data):
        device = Device(
            mac_address=data['mac_address'],
            battery=data.get('battery'),
            user_id=data.get('user_id'),
            rssi=data.get('rssi'),
            timestamp=datetime.utcnow(),
            radius=data.get('radius'),
            mac_ap=data.get('mac_ap')
        )
        db.session.add(device)
        db.session.commit()
        return  {
            "id": device.id,
            "mac_address": device.mac_address,
            "battery": device.battery,
            "user_id": device.user_id,
            "rssi": device.rssi,
            "timestamp": device.timestamp.isoformat() if device.timestamp else None,
            "radius": device.radius,
            "mac_ap": device.mac_ap
        }

    @staticmethod
    def get_device_by_id(device_id):
        device = Device.query.get(device_id)
        if device:
            return {
                "id": device.id,
                "mac_address": device.mac_address,
                "battery": device.battery,
                "user_id": device.user_id,
                "rssi": device.rssi,
                "timestamp": device.timestamp.isoformat() if device.timestamp else None,
                "radius": device.radius,
                "mac_ap": device.mac_ap
            }
        return None

    @staticmethod
    def update_device(device_id, data):
        device = Device.query.get(device_id)
        if device:
            for key in data:
                if hasattr(device, key):
                    setattr(device, key, data[key])
            db.session.commit()
            return {
                "message": "Device updated successfully",
                "device": {
                    "id": device.id,
                    "mac_address": device.mac_address,
                    "battery": device.battery,
                    "user_id": device.user_id,
                    "rssi": device.rssi,
                    "timestamp": device.timestamp.isoformat() if device.timestamp else None,
                    "radius": device.radius,
                    "mac_ap": device.mac_ap
                }
            }
        return None

    @staticmethod
    def delete_device(device_id):
        device = Device.query.get(device_id)
        if device:
            db.session.delete(device)
            db.session.commit()
            return True
        return False