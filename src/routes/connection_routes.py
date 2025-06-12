from flask import Blueprint, jsonify, request
from src.services import ConnectionService

connection_bp  = Blueprint('connection', __name__)

@connection_bp.route('/connection', methods=['POST'])
def create_connection():
    data = request.json
    try:
        conn = ConnectionService.create_connection(data)
        return jsonify({'message': 'Conexión creada', 'id': conn.id}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@connection_bp.route('/connection', methods=['GET'])
def get_connections():
    conns = ConnectionService.get_all_connections()
    return jsonify([{
        'id': c.id,
        'device_id': c.device_id,
        'access_point_id': c.access_point_id,
        'timestamp': c.timestamp.isoformat(),
        'rssi': c.rssi
    } for c in conns])

@connection_bp.route('/connection/<int:conn_id>', methods=['DELETE'])
def delete_connection(conn_id):
    deleted = ConnectionService.delete_connection(conn_id)
    if not deleted:
        return jsonify({'error': 'Conexión no encontrada'}), 404
    return jsonify({'message': 'Conexión eliminada'})