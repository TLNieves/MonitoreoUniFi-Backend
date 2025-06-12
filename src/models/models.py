from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class AccessPoint(db.Model):
    __tablename__ = 'access_point'
    id = db.Column(db.Integer, primary_key=True)
    mac_address = db.Column(db.String(17), unique=True, nullable=False)
    ap_position_x = db.Column(db.Integer)
    ap_position_y = db.Column(db.Integer)

class Device(db.Model):
    __tablename__ = 'device'
    id = db.Column(db.Integer, primary_key=True)
    mac_address = db.Column(db.String(17), nullable=False)
    battery = db.Column(db.Integer)
    user_id = db.Column(db.Integer)
    rssi = db.Column(db.Float)
    timestamp = db.Column(db.DateTime)
    ssid = db.Column(db.String(17))
    mac_ap = db.Column(db.String(17), db.ForeignKey('access_point.mac_address'))
    ip_address = db.Column(db.String(17), nullable=False)

class Item(db.Model):
    __tablename__ = 'items'
    id = db.Column(db.Integer, primary_key=True)
    item_name = db.Column(db.String(100), nullable=False)
    item_position_x = db.Column(db.Integer)
    item_position_y = db.Column(db.Integer)

class Order(db.Model):
    __tablename__ = 'orders'
    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(db.Integer, db.ForeignKey('device.id'), nullable=False)
    order_start = db.Column(db.Date)
    order_end = db.Column(db.Date)

class OrderItem(db.Model):
    __tablename__ = 'order_items'
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), primary_key=True)
    item_id = db.Column(db.Integer, db.ForeignKey('items.id'), primary_key=True)

class Connection(db.Model):
    __tablename__ = 'connection'
    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(db.Integer, db.ForeignKey('device.id'), nullable=False)
    access_point_id = db.Column(db.Integer, db.ForeignKey('access_point.id'), nullable=True)
    timestamp = db.Column(db.DateTime, nullable=False)
    rssi = db.Column(db.Float, nullable=False)