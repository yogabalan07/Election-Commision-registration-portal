import os
import logging
from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from config import Config
from utils.database import init_db
from routes.auth import auth_bp
from routes.voters import voters_bp
from routes.approval import approval_bp
from routes.export import export_bp
from routes.statistics import stats_bp
from routes.users import users_bp


def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)

    # Create necessary directories
    os.makedirs("instance", exist_ok=True)
    os.makedirs("logs", exist_ok=True)

    # Setup logging
    logging.basicConfig(
        filename="logs/app.log",
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
    )

    # Initialize extensions
    CORS(app, supports_credentials=True)
    JWTManager(app)

    # Initialize database
    init_db(app.config["DATABASE_PATH"])

    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(voters_bp, url_prefix="/api/voters")
    app.register_blueprint(approval_bp, url_prefix="/api/approval")
    app.register_blueprint(export_bp, url_prefix="/api/export")
    app.register_blueprint(stats_bp, url_prefix="/api/stats")
    app.register_blueprint(users_bp, url_prefix="/api/users")

    @app.route("/api/health")
    def health():
        return {"status": "ok", "message": "Server is running"}

    return app