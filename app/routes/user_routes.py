from flask import Blueprint
from ..controllers.user_controller import register, login, profile, logout

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

auth_bp.route("/register", methods=["POST"])(register)
auth_bp.route("/login", methods=["POST"])(login)
auth_bp.route("/profile", methods=["GET"])(profile)
auth_bp.route("/logout", methods=["POST"])(logout)

def register_user_routes(app):
    app.register_blueprint(auth_bp)