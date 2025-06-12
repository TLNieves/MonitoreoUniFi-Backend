from datetime import datetime
from sqlalchemy import func

from src.models import Device, db, Connection, AccessPoint
from src.services.connection_services import ConnectionService
from src.services.access_point_services import AccessPointService
from src.utils.trilaterate import rssi_to_distance, trilaterate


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
    def get_latest_devices():
        # Subconsulta para obtener el último timestamp de cada mac_address
        subquery = db.session.query(
            Device.mac_address,
            func.max(Device.timestamp).label('max_timestamp')
        ).group_by(Device.mac_address).subquery()

        # Unir con la tabla original para obtener todos los datos
        latest_devices = Device.query.join(
            subquery,
            db.and_(
                Device.mac_address == subquery.c.mac_address,
                Device.timestamp == subquery.c.max_timestamp
            )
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
            for d in latest_devices
        ]

    @staticmethod
    def create_device(data):
        # Parse timestamp if provided, otherwise use utcnow
        timestamp = data.get('timestamp')
        if timestamp:
            timestamp = datetime.fromisoformat(timestamp)
        else:
            timestamp = datetime.utcnow()

        device = Device(
            mac_address=data['mac_address'],
            battery=data.get('battery'),
            user_id=data.get('user_id'),
            rssi=data.get('rssi'),
            timestamp=timestamp,
            radius=data.get('radius'),
            mac_ap=data.get('mac_ap'),
            ip_address=data.get('ip_address')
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
            "mac_ap": device.mac_ap,
            "ip_address": device.ip_address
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
                "mac_ap": device.mac_ap,
                "ip_address": device.ip_address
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
                    "mac_ap": device.mac_ap,
                    "ip_address": device.ip_address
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

    @staticmethod
    def get_last_device_entries(mac_address, limit=3):
        entries = Device.query.filter_by(mac_address=mac_address).order_by(Device.timestamp.desc()).limit(limit).all()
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
            for d in entries
        ]
    @staticmethod
    def get_estimated_positions_for_multiple_devices(device_ids, start, end):
        grouped = ConnectionService.get_grouped_connections_for_devices(device_ids, start, end)

        estimated_positions = []

        # Access Points fijos (ubicaciones de respaldo si faltan reales)
        fallback_aps = [
            (0, 0),  # esquina inferior izquierda
            (10, 0),  # esquina inferior derecha
            (0, 10)  # esquina superior izquierda
        ]

        for ts, conns in grouped.items():
            positions = []
            distances = []

            # Buscar las coordenadas reales de los APs asociados a cada conexión
            for conn in conns:
                ap_pos = AccessPointService.get_ap_position_by_mac(conn.mac_ap)
                if ap_pos:
                    positions.append(ap_pos)
                    distances.append(rssi_to_distance(conn.rssi))

            # Agregar APs fijos si hay menos de 3
            while len(positions) < 3:
                fallback_index = len(positions)
                positions.append(fallback_aps[fallback_index])
                distances.append(rssi_to_distance(-100))  # simulación con RSSI débil

            # Evitar casos inválidos
            if len(positions) != 3:
                continue

            pos = trilaterate(
                positions[0], distances[0],
                positions[1], distances[1],
                positions[2], distances[2]
            )
            if pos:
                estimated_positions.append({
                    'timestamp': ts.isoformat(),
                    'x': pos[0],
                    'y': pos[1]
                })

        return estimated_positions

    @staticmethod
    def create_device_with_connections(data):
        # 1. Parsear timestamp
        timestamp = datetime.fromisoformat(data['timestamp']) if 'timestamp' in data else datetime.utcnow()

        # 2. Crear el Device
        device = Device(
            mac_address=data['mac_address'],
            battery=data.get('battery'),
            user_id=data.get('user_id'),
            rssi=data.get('rssi'),
            timestamp=timestamp,
            radius=data.get('radius'),
            mac_ap=data.get('mac_ap'),
            ip_address=data.get('ip_address')
        )
        db.session.add(device)
        db.session.commit()  # necesitamos el ID para las conexiones

        # 3. Crear conexiones, incluso si el AP no existe (access_point_id = None)
        for conn_data in data.get('connections', []):
            ap = AccessPoint.query.filter_by(mac_address=conn_data['mac_ap']).first()

            connection = Connection(
                device_id=device.id,
                access_point_id=ap.id if ap else None,
                timestamp=timestamp,
                rssi=conn_data['rssi']
            )
            db.session.add(connection)

        db.session.commit()

        return {
            "device_id": device.id,
            "connections_created": len(data.get('connections', []))
        }