
from flask import request, jsonify
from marshmallow import ValidationError
from app.schemas.category_schema import CategorySchema
from app.models.category import (
    create_category,
    update_category,
    delete_category,
    find_category_by_id,
    get_categories_with_details,
    get_category_with_details_by_id
)
from flask_jwt_extended import get_jwt_identity, jwt_required
from app.middleware.role_required import role_required

category_schema = CategorySchema()


@jwt_required()
@role_required(["admin"])
def create_category_controller():
    try:
        data = category_schema.load(request.json, partial=True)
    except ValidationError as err:
        return jsonify(err.messages), 400

    user_id = get_jwt_identity()

    # Service logic moved here
    category = create_category(
        data["category_name"],
        data["product_id"],
        data["price"],
        user_id,
        user_id
    )

    return jsonify({
        "message": "Category created successfully",
        "category": {
            "_id": str(category.get("_id")),
            "category_name": category.get("category_name"),
            "product_id": str(category.get("product_id")),
            "price": category.get("price"),
            "created_at": category.get("created_at").isoformat() if category.get("created_at") else None,
            "updated_at": category.get("updated_at").isoformat() if category.get("updated_at") else None,
            "created_by": str(category.get("created_by")),
            "updated_by": str(category.get("updated_by")),
        }
    }), 201


@jwt_required()
@role_required(["admin", "user"])
def list_categories():
    # Service logic moved here
    categories = get_categories_with_details()

    serialized = []
    for c in categories:
        serialized.append({
            "_id": str(c.get("_id")),
            "category_name": c.get("category_name"),
            "product_id": str(c.get("product_id")),
            "product_name": c.get("product_name"),
            "price": c.get("price"),
            "created_at": c.get("created_at").isoformat() if c.get("created_at") else None,
            "updated_at": c.get("updated_at").isoformat() if c.get("updated_at") else None,
            "created_by": str(c.get("created_by")),
            "updated_by": str(c.get("updated_by")),
        })
    return jsonify({"message": "Categories retrieved successfully", "categories": serialized}), 200


@jwt_required()
@role_required(["admin", "user"])
def get_category_by_id_controller(category_id):
    # Service logic moved here
    category = get_category_with_details_by_id(category_id)
    if not category:
        return jsonify({"error": "Category not found"}), 404

    return jsonify({
        "message": "Category retrieved successfully",
        "category": {
            "_id": str(category.get("_id")),
            "category_name": category.get("category_name"),
            "product_id": str(category.get("product_id")),
            "product_name": category.get("product_name"),
            "price": category.get("price"),
            "created_at": category.get("created_at").isoformat() if category.get("created_at") else None,
            "updated_at": category.get("updated_at").isoformat() if category.get("updated_at") else None,
            "created_by": str(category.get("created_by")),
            "updated_by": str(category.get("updated_by")),
        }
    }), 200


@jwt_required()
@role_required(["admin"])
def update_category_controller(category_id):
    try:
        data = category_schema.load(request.json, partial=True)
    except ValidationError as err:
        return jsonify(err.messages), 400

    user_id = get_jwt_identity()

    # Service logic moved here
    category = update_category(category_id, data, user_id)
    if not category:
        return jsonify({"error": "Category not found"}), 404

    return jsonify({"category": category}), 200


@jwt_required()
@role_required(["admin"])
def delete_category_controller(category_id):
    user_id = get_jwt_identity()

    # Service logic moved here
    result = delete_category(category_id, user_id)
    if result.deleted_count == 0:
        return jsonify({"error": "Category not found"}), 404

    return jsonify({"message": "Category deleted successfully"}), 200
