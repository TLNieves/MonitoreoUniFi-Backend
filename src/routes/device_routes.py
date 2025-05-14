from flask import Blueprint, jsonify

from src.models import Device

device_bp  = Blueprint('area', __name__)

@device_bp.route("/devices", methods=["GET"])
def get_devices():
    devices = Device.query.all()
    result = [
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
    return jsonify(result)
