from flask import Blueprint
from app.controllers.category_controller import (
    create_category_controller,
    list_categories,
    get_category_by_id_controller,
    update_category_controller,
    delete_category_controller
)

category_bp = Blueprint("category", __name__, url_prefix="/categories")

category_bp.route("/create", methods=["POST"])(create_category_controller)
category_bp.route("/list", methods=["GET"])(list_categories)          # aggregated list
category_bp.route("/<string:category_id>", methods=["GET"])(get_category_by_id_controller)  # single category with details
category_bp.route("/update/<string:category_id>", methods=["PATCH"])(update_category_controller)
category_bp.route("/delete/<string:category_id>", methods=["DELETE"])(delete_category_controller)

def register_category_routes(app):
    app.register_blueprint(category_bp)
