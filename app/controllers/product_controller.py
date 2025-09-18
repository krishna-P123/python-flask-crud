from flask import request, jsonify
from marshmallow import ValidationError
from app.schemas.product_schema import ProductSchema
from app.models.product import create_product, get_all_products, find_product_by_id, update_product, delete_product
from flask_jwt_extended import get_jwt_identity, jwt_required
from app.middleware.role_required import role_required

product_schema = ProductSchema()

@jwt_required()
@role_required(["admin"])
def create_product_controller():
    try:
        data = product_schema.load(request.json, partial=True)
    except ValidationError as err:
        return jsonify(err.messages), 400

    user_id = get_jwt_identity()

    # Service logic
    product = create_product(
        data["product_name"],
        data.get("description", ""),
        data["price"],
        data["brand"],
        data["quantity"],
        user_id,
        user_id
    )

    return jsonify({
        "message": "Product created successfully",
        "product": {
            "_id": str(product.get("_id")),
            "product_name": product.get("product_name"),
            "description": product.get("description"),
            "price": product.get("price"),
            "brand": product.get("brand"),
            "quantity": product.get("quantity"),
            "created_at": product.get("created_at").isoformat() if product.get("created_at") else None,
            "created_by": str(product.get("created_by")),
            "updated_by": str(product.get("updated_by")),
            "updated_at": product.get("updated_at").isoformat() if product.get("updated_at") else None
        }
    }), 201


@jwt_required()
@role_required(["admin", "user"])
def list_products():
    # Service logic
    products = get_all_products()

    serialized_products = []
    for response in products:
        serialized_products.append({
            "_id": str(response.get("_id")),
            "product_name": response.get("product_name"),
            "description": response.get("description"),
            "price": response.get("price"),
            "brand": response.get("brand"),
            "quantity": response.get("quantity"),
            "created_at": response.get("created_at").isoformat() if response.get("created_at") else None,
            "created_by": str(response.get("created_by")),
            "updated_by": str(response.get("updated_by")),
            "updated_at": response.get("updated_at").isoformat() if response.get("updated_at") else None
        })

    return jsonify({
        "message": "Products retrieved successfully",
        "products": serialized_products
    }), 200


@jwt_required()
@role_required(["admin"])
def update_product_controller(product_id):
    try:
        data = product_schema.load(request.json, partial=True)
    except ValidationError as err:
        return jsonify(err.messages), 400

    user_id = get_jwt_identity()

    # Service logic
    product = update_product(product_id, data, user_id)
    if not product:
        return jsonify({"error": "Product not found"}), 404

    return jsonify({
        "message": "Product updated successfully",
        "product": product
    }), 200


@jwt_required()
@role_required(["admin"])
def delete_product_controller(product_id):
    user_id = get_jwt_identity()

    # Service logic
    result = delete_product(product_id, user_id)
    if result.deleted_count == 0:
        return jsonify({"error": "Product not found"}), 404

    return jsonify({
        "message": "Product deleted successfully"
    }), 200
