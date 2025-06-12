from flask import Blueprint, jsonify, request
from src.services import OrderService

order_bp  = Blueprint('order', __name__)

@order_bp.route('/', methods=['GET'])
def get_orders():
    return jsonify(OrderService.get_all_orders())


@order_bp.route('/<int:order_id>', methods=['GET'])
def get_order(order_id):
    order = OrderService.get_order_by_id(order_id)
    return jsonify(order) if order else (jsonify({'error': 'Order not found'}), 404)


@order_bp.route('/', methods=['POST'])
def create_order():
    data = request.json
    created = OrderService.create_order(data)
    return jsonify(created), 201


@order_bp.route('/<int:order_id>', methods=['PUT'])
def update_order(order_id):
    data = request.json
    updated = OrderService.update_order(order_id, data)
    return jsonify(updated) if updated else (jsonify({'error': 'Order not found'}), 404)


@order_bp.route('/<int:order_id>', methods=['DELETE'])
def delete_order(order_id):
    deleted = OrderService.delete_order(order_id)
    return ('', 204) if deleted else (jsonify({'error': 'Order not found'}), 404)

@order_bp.route('/<int:order_id>/items', methods=['GET'])
def get_order_items(order_id):
    items = OrderService.get_order_items(order_id)
    return jsonify(items) if items else (jsonify({'error': 'Order not found'}), 404)

@order_bp.route('/<int:order_id>/devices', methods=['GET'])
def get_order_devices(order_id):
    devices = OrderService.get_order_devices(order_id)
    return jsonify(devices) if devices is not None else (jsonify({'error': 'Order or device not found'}), 404)

@order_bp.route('/<int:order_id>/items', methods=['POST'])
def add_items_to_order(order_id):
    data = request.json
    if not data or 'item_ids' not in data:
        return jsonify({'error': 'item_ids array is required'}), 400
    
    if not isinstance(data['item_ids'], list):
        return jsonify({'error': 'item_ids must be an array'}), 400

    result = OrderService.add_items_to_order(order_id, data['item_ids'])
    if result:
        return jsonify(result), 201
    return jsonify({'error': 'Order not found or items could not be added'}), 404

@order_bp.route('/<int:order_id>/positions', methods=['GET'])
def order_positions(order_id):
    result = OrderService.get_estimated_positions_for_order(order_id)
    if result is None:
        return jsonify({'error': 'Pedido no encontrado o sin datos'}), 404
    return jsonify(result)