from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from ..extensions import pymongo
from bson import ObjectId


def create_user(first_name, last_name, email, password, role):
    user = {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "password": generate_password_hash(password),
        "role": role,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }
    result = pymongo.db.users.insert_one(user)
    return pymongo.db.users.find_one({"_id": result.inserted_id})

def find_user_by_email(email):
    return pymongo.db.users.find_one({"email": email})

def find_user_by_id(user_id):
    try:
        return pymongo.db.users.find_one({"_id": ObjectId(user_id)})
    except:
        return None

def check_password(user, password):
    return check_password_hash(user["password"], password)
