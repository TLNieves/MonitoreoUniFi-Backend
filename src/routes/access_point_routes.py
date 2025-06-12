from flask import Blueprint, jsonify, request
from src.services import AccessPointService

ap_bp  = Blueprint('access_point', __name__)

@ap_bp.route('/access_points', methods=['GET'])
def get_access_points():
    return jsonify(AccessPointService.get_all_access_points())


@ap_bp.route('/<int:ap_id>', methods=['GET'])
def get_access_point(ap_id):
    ap = AccessPointService.get_access_point_by_id(ap_id)
    return jsonify(ap) if ap else (jsonify({'error': 'Access point not found'}), 404)


@ap_bp.route('/', methods=['POST'])
def create_access_point():
    data = request.json
    created = AccessPointService.create_access_point(data)
    return jsonify(created), 201


@ap_bp.route('/<int:ap_id>', methods=['PUT'])
def update_access_point(ap_id):
    data = request.json
    updated = AccessPointService.update_access_point(ap_id, data)
    return jsonify(updated) if updated else (jsonify({'error': 'Access point not found'}), 404)


@ap_bp.route('/<int:ap_id>', methods=['DELETE'])
def delete_access_point(ap_id):
    deleted = AccessPointService.delete_access_point(ap_id)
    return ('', 204) if deleted else (jsonify({'error': 'Access point not found'}), 404)