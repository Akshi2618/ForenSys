"""
app.py — ForenSys Backend (Flask API + Static Frontend Server with Role-Based Dashboard Routing)
"""
from flask import Flask, jsonify, send_from_directory, redirect, request
from flask_cors import CORS
from config import Config
from db import init_pool
from routes import register_blueprints
import os

def create_app() -> Flask:
    app = Flask(__name__, static_folder="frontend", static_url_path="")
    app.secret_key = Config.SECRET_KEY
    app.config["DEBUG"] = Config.DEBUG
    app.url_map.strict_slashes = False  # Allows both /api/cases and /api/cases/ seamlessly

    CORS(app, supports_credentials=True)

    with app.app_context():
        try:
            init_pool()
            print("[INFO] Database connection pool initialised.")
        except Exception as exc:
            print(f"[WARNING] Could not connect to database: {exc}")

    register_blueprints(app)

    @app.get("/api/health")
    def health():
        return jsonify({"status": "ok", "service": "ForenSys API"}), 200

    @app.get("/")
    def root():
        return send_from_directory(app.static_folder, "index.html")

    # Role Dashboard Routes according to System Requirements
    @app.get("/admin/dashboard")
    @app.get("/jmo/dashboard")
    @app.get("/pathologist/dashboard")
    @app.get("/nurse/dashboard")
    @app.get("/evidence/dashboard")
    @app.get("/laboratory/dashboard")
    @app.get("/clerk/dashboard")
    def role_dashboard():
        return send_from_directory(app.static_folder, "dashboard.html")

    @app.get("/access-denied")
    def access_denied():
        return send_from_directory(app.static_folder, "403.html")

    @app.errorhandler(403)
    def forbidden(e):
        if request.path.startswith("/api/"):
            return jsonify({"error": "You are not authorized to access this resource."}), 403
        return send_from_directory(app.static_folder, "403.html"), 403

    @app.errorhandler(404)
    def not_found(e):
        if request.path.startswith("/api/"):
            return jsonify({"error": "Resource not found."}), 404
        return send_from_directory(app.static_folder, "index.html")

    @app.errorhandler(500)
    def internal_error(e):
        return jsonify({"error": "Internal server error.", "detail": str(e)}), 500

    return app

if __name__ == "__main__":
    application = create_app()
    application.run(host="0.0.0.0", port=5000, debug=Config.DEBUG)
