from flask import request, jsonify
from marshmallow import ValidationError
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app.schemas.user_schema import UserRegisterSchema, UserLoginSchema
from app.models.user import create_user, find_user_by_email, find_user_by_id, check_password

register_schema = UserRegisterSchema()
login_schema = UserLoginSchema()


def register():
    try:
        data = register_schema.load(request.json)
    except ValidationError as err:
        return jsonify(err.messages), 400

    # Service logic moved here
    if find_user_by_email(data["email"]):
        return jsonify({"error": "Email already exists"}), 400

    user = create_user(
        data["first_name"],
        data["last_name"],
        data["email"],
        data["password"],
        data["role"]
    )
    user.pop("password", None)

    return jsonify({"message": "User registered successfully", "user": user}), 201


def login():
    try:
        data = login_schema.load(request.json)
    except ValidationError as err:
        return jsonify(err.messages), 400

    # Service logic moved here
    user = find_user_by_email(data["email"])
    if not user or not check_password(user, data["password"]):
        return jsonify({"error": "Invalid credentials"}), 401

    role = user.get("role")

    token = create_access_token(
        identity=str(user["_id"]),
        additional_claims={"role": role}
    )
    return jsonify({
        "message": "User logged in successfully",
        "access_token": token,
        "user": {
            "id": str(user["_id"]),
            "first_name": user["first_name"],
            "last_name": user["last_name"],
            "email": user["email"],
            "created_at": user["created_at"].isoformat() if user["created_at"] else None,
            "updated_at": user["updated_at"].isoformat() if user["updated_at"] else None,
            "role": role
        }
    }), 200


@jwt_required()
def profile():
    user_id = get_jwt_identity()

    # Service logic moved here
    user = find_user_by_id(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    return jsonify({
        "message": "User profile retrieved successfully",
        "user": {
            "id": str(user.get("_id")),
            "first_name": user.get("first_name"),
            "last_name": user.get("last_name"),
            "email": user.get("email"),
            "created_at": user.get("created_at").isoformat() if user.get("created_at") else None,
            "updated_at": user.get("updated_at").isoformat() if user.get("updated_at") else None,
            "role": user.get("role")
        }
    }), 200


@jwt_required()
def logout():
    return jsonify({"message": "User logged out successfully"}), 200

