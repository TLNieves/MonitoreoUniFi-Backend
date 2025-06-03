# app.py
from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv  # <-- NUEVO

load_dotenv()

from src.models import db
from src.config import Config
from src.routes import item_bp, order_bp, ap_bp
from src.routes.device_routes import device_bp


app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
app.url_map.strict_slashes = False
CORS(app,
     origins=["http://localhost:3000", "http://bucketwebpage-gr7.s3-website.us-east-2.amazonaws.com"],
     methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
     allow_headers=["Authorization", "Content-Type"])

with app.app_context():
    db.create_all()  # Crea las tablas si no existen
#Rutas
app.register_blueprint(device_bp, url_prefix='/api/device')
app.register_blueprint(item_bp, url_prefix='/api/item')
app.register_blueprint(order_bp, url_prefix='/api/order')
app.register_blueprint(ap_bp, url_prefix='/api/ap')

@app.route("/")
def index():
    return "API Logística: Base de datos conectada."

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)