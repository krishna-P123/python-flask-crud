import os
from flask import Flask, jsonify
from app.config import Config
from app.extensions import pymongo, jwt


def create_app():
    app = Flask(__name__)

    # Load config from env / Config
    app.config.from_object(Config)

    # Initialize extensions
    pymongo.init_app(app)
    jwt.init_app(app)

    # create unique index for users email (safe to run multiple times)
    try:
        with app.app_context():
            pymongo.db.users.create_index('email', unique=True)
    except Exception:
        pass

    # Register blueprints (routes)
    from .user_routes import register_user_routes
    from .product_routes import register_product_routes

    register_user_routes(app)
    register_product_routes(app) 

    # Home route
    @app.route('/')
    def home():
        return jsonify({'msg': 'Backend is working 🚀'})
        
    return app
