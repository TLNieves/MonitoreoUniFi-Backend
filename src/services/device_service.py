from src.models import Device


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
