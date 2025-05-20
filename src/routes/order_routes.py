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