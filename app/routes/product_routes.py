from flask import Blueprint
from app.controllers.product_controller import create_product_controller, list_products, update_product_controller, delete_product_controller


product_bp = Blueprint("product", __name__, url_prefix="/products")

product_bp.route("/create", methods=["POST"])(create_product_controller)
product_bp.route("/list", methods=["GET"])(list_products)
product_bp.route("/update/<string:product_id>", methods=["PATCH"])(update_product_controller)
product_bp.route("/delete/<string:product_id>", methods=["DELETE"])(delete_product_controller)

def register_product_routes(app):
    app.register_blueprint(product_bp)
