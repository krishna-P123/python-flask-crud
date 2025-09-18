# import os
# from flask import Flask, jsonify
# from .config import Config
# from .extensions import mongo, jwt


# def create_app():
#     app = Flask(__name__)

#     # Load config from env / Config
#     app.config.from_object(Config)

#     # Initialize extensions
#     mongo.init_app(app)
#     jwt.init_app(app)

#     # create unique index for users email (safe to run multiple times)
#     try:
#         with app.app_context():
#             mongo.db.users.create_index('email', unique=True)
#     except Exception:
#         pass

#     # Register blueprints (routes)
#     from app.routes.user_routes import register_user_routes
#     from app.routes.product_routes import register_product_routes


#     register_user_routes(app)
#     register_product_routes(app)    
#     # Home route
#     @app.route('/')
#     def home():
#         return jsonify({'msg': 'Backend is working 🚀'})

#     return app
import os
from flask import Flask, jsonify
from .config import Config
from .extensions import pymongo, jwt
from pymongo.errors import ConnectionFailure


def create_app():
    app = Flask(__name__)

    # Load config from env / Config
    app.config.from_object(Config)

    # Initialize extensions
    pymongo.init_app(app)
    jwt.init_app(app)

    # Check MongoDB connection
    try:
        with app.app_context():
            pymongo.cx.admin.command('ping')  # ping the Mongo server
            print("✅ MongoDB connection successful")
            
            # create unique index for users email (safe to run multiple times)
            pymongo.db.users.create_index('email', unique=True)
    except ConnectionFailure as e:
        print("❌ MongoDB connection failed:", e)

    # Register blueprints (routes)
    from app.routes.user_routes import register_user_routes
    from app.routes.product_routes import register_product_routes
    from app.routes.category_routes import register_category_routes

    register_user_routes(app)
    register_product_routes(app)
    register_category_routes(app)


    # Home route
    @app.route('/')
    def home():
        return jsonify({'msg': 'Backend is working 🚀'})

    # Health check route for DB
    @app.route('/health')
    def health():
        try:
            pymongo.cx.admin.command('ping')
            return jsonify({"status": "ok", "database": "connected"}), 200
        except Exception as e:
            return jsonify({"status": "error", "database": str(e)}), 500

    return app
