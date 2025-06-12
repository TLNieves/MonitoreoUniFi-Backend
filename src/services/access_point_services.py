from src.models import AccessPoint, db

class AccessPointService:
    @staticmethod
    def get_all_access_points():
        aps = AccessPoint.query.all()
        return [
            {
                "id": ap.id,
                "mac_address": ap.mac_address,
                "ap_position_x": ap.ap_position_x,
                "ap_position_y": ap.ap_position_y
            }
            for ap in aps
        ]

    @staticmethod
    def get_access_point_by_id(ap_id):
        ap = AccessPoint.query.get(ap_id)
        if ap:
            return {
                "id": ap.id,
                "mac_address": ap.mac_address,
                "ap_position_x": ap.ap_position_x,
                "ap_position_y": ap.ap_position_y
            }
        return None

    @staticmethod
    def create_access_point(data):
        ap = AccessPoint(
            mac_address=data['mac_address'],
            ap_position_x=data.get('ap_position_x'),
            ap_position_y=data.get('ap_position_y')
        )
        db.session.add(ap)
        db.session.commit()
        return {
            "id": ap.id,
            "mac_address": ap.mac_address,
            "ap_position_x": ap.ap_position_x,
            "ap_position_y": ap.ap_position_y
        }

    @staticmethod
    def update_access_point(ap_id, data):
        ap = AccessPoint.query.get(ap_id)
        if ap:
            for key in data:
                setattr(ap, key, data[key])
            db.session.commit()
            return {
                "id": ap.id,
                "mac_address": ap.mac_address,
                "ap_position_x": ap.ap_position_x,
                "ap_position_y": ap.ap_position_y
            }
        return None

    @staticmethod
    def delete_access_point(ap_id):
        ap = AccessPoint.query.get(ap_id)
        if ap:
            db.session.delete(ap)
            db.session.commit()
            return True
        return False

    @staticmethod
    def get_ap_position_by_mac(mac_address):
        ap = AccessPoint.query.filter_by(mac_address=mac_address).first()
        if ap and ap.ap_position_x is not None and ap.ap_position_y is not None:
            return (ap.ap_position_x, ap.ap_position_y)
        return None