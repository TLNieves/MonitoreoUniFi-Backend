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