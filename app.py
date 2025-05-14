# app.py
from flask import Flask
from flask_cors import CORS

from src.models import db
from src.config import Config
from src.routes.device_routes import device_bp

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
CORS(app, resources={r"/*": {"origins": "*"}})


#Rutas
app.register_blueprint(device_bp, url_prefix='/api/device')

@app.route("/")
def index():
    return "API Logística: Base de datos conectada."

if __name__ == "__main__":
    with app.app_context():
        db.create_all()  # Crea las tablas si no existen
    app.run(host='0.0.0.0', port=5000)