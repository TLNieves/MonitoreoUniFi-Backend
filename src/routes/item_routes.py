from flask import Blueprint, jsonify, request
from src.services import ItemService

item_bp  = Blueprint('item', __name__)

@item_bp.route('/', methods=['GET'])
def get_items():
    return jsonify(ItemService.get_all_items())


@item_bp.route('/<int:item_id>', methods=['GET'])
def get_item(item_id):
    item = ItemService.get_item_by_id(item_id)
    return jsonify(item) if item else (jsonify({'error': 'Item not found'}), 404)


@item_bp.route('/', methods=['POST'])
def create_item():
    data = request.json
    created = ItemService.create_item(data)
    return jsonify(created), 201


@item_bp.route('/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    data = request.json
    updated = ItemService.update_item(item_id, data)
    return jsonify(updated) if updated else (jsonify({'error': 'Item not found'}), 404)


@item_bp.route('/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    deleted = ItemService.delete_item(item_id)
    return ('', 204) if deleted else (jsonify({'error': 'Item not found'}), 404)