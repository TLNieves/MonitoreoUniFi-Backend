from flask import Blueprint, jsonify, request
from src.services import DeviceService

device_bp  = Blueprint('device', __name__)

@device_bp.route('/', methods=['GET'])
def get_devices():
    return jsonify(DeviceService.get_all_devices())


@device_bp.route('/latest', methods=['GET'])
def get_latest_devices():
    return jsonify(DeviceService.get_latest_devices())


@device_bp.route('/<int:device_id>', methods=['GET'])
def get_device(device_id):
    device = DeviceService.get_device_by_id(device_id)
    return jsonify(device) if device else (jsonify({'error': 'Device not found'}), 404)


@device_bp.route('/', methods=['POST'])
def create_device():
    data = request.json
    created = DeviceService.create_device(data)
    return jsonify(created), 201


@device_bp.route('/<int:device_id>', methods=['PUT'])
def update_device(device_id):
    data = request.json
    updated = DeviceService.update_device(device_id, data)
    return jsonify(updated) if updated else (jsonify({'error': 'Device not found'}), 404)


@device_bp.route('/<int:device_id>', methods=['DELETE'])
def delete_device(device_id):
    deleted = DeviceService.delete_device(device_id)
    return ('', 204) if deleted else (jsonify({'error': 'Device not found'}), 404)

@device_bp.route('/<mac_address>/last_entries', methods=['GET'])
def get_last_entries_for_device(mac_address):
    #Ultimas 3 entradas de un device para obtener la posicion actual del device
    entries = DeviceService.get_last_device_entries(mac_address)
    return jsonify(entries) if entries else (jsonify({'error': 'No entries found'}), 404)

@device_bp.route('/<int:device_id>/real_pos', methods=['GET'])
def get_device_last_position(device_id):
    device_ids=[]
    device = DeviceService.get_device_by_id(device_id)
    timestamp = device.get("timestamp") if device else None
    device_ids.append(device_id)
    try:
        result = DeviceService.get_estimated_positions_for_multiple_devices(device_ids,timestamp, timestamp)
        return jsonify(result), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@device_bp.route('/with-connections', methods=['POST', 'PUT'])
def create_device_with_connections():
    data = request.get_json()
    try:
        result = DeviceService.create_device_with_connections(data)
        return jsonify(result), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400