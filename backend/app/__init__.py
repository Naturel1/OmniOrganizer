import os
from flask import Flask, jsonify

def create_app():
    app = Flask(__name__)

    @app.get("/")
    def index():
        return jsonify({"message": "Welcome to OmniOrganizer API", "version": "1.0.0"})

    @app.get("/api/health")
    def health_check():
        return jsonify({"status": "ok", "message": "Backend is running"})

    return app
