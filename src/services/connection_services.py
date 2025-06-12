from datetime import datetime

from src.models import Connection, db
from collections import defaultdict

class ConnectionService:

    @staticmethod
    def create_connection(data):
        conn = Connection(
            device_id=data['device_id'],
            access_point_id=data.get('access_point_id'),
            timestamp=datetime.fromisoformat(data['timestamp']),
            rssi=data['rssi']
        )
        db.session.add(conn)
        db.session.commit()
        return conn

    @staticmethod
    def get_all_connections():
        return Connection.query.all()

    @staticmethod
    def delete_connection(conn_id):
        conn = Connection.query.get(conn_id)
        if not conn:
            return None
        db.session.delete(conn)
        db.session.commit()
        return conn

    @staticmethod
    def get_grouped_connections_for_devices(device_ids, start, end):
        connections = Connection.query \
            .filter(Connection.device_id.in_(device_ids)) \
            .filter(Connection.timestamp >= start) \
            .filter(Connection.timestamp <= end) \
            .order_by(Connection.timestamp.asc()) \
            .all()

        grouped = defaultdict(list)
        for conn in connections:
            grouped[conn.timestamp].append(conn)

        return grouped
