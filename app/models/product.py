from datetime import datetime
from ..extensions import pymongo
from bson import ObjectId

def create_product(product_name, description, price, brand, quantity, created_by, updated_by):
    product = {
        "product_name": product_name,
        "description": description,
        "price": price,
        "brand": brand,
        "quantity": quantity,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
        "created_by": ObjectId(created_by), 
        "updated_by": ObjectId(updated_by) 
        # "created_by": created_by,
        # "updated_by": updated_by
    }
    result = pymongo.db.products.insert_one(product)
    return pymongo.db.products.find_one({"_id": result.inserted_id})

def get_all_products():
    return list(pymongo.db.products.find())

def find_product_by_id(product_id):
    try:
        return pymongo.db.products.find_one({"_id": ObjectId(product_id)})
    except:
        return None

def update_product(product_id, data, user_id):
    data["updated_by"] = ObjectId(user_id)
    data["updated_at"] = datetime.utcnow()
    pymongo.db.products.update_one({"_id": ObjectId(product_id)}, {"$set": data})
    return find_product_by_id(product_id)   

def delete_product(product_id, user_id):
    data = {
        "updated_at": datetime.utcnow(),
        "updated_by": ObjectId(user_id)   
    }
    pymongo.db.products.update_one({"_id": ObjectId(product_id)}, {"$set": data})
    return pymongo.db.products.delete_one({"_id": ObjectId(product_id)})
