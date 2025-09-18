from datetime import datetime
from ..extensions import pymongo
from bson import ObjectId

def create_category(category_name, product_id, price, created_by, updated_by):
    category = {
        "category_name": category_name,
        "product_id": ObjectId(product_id),
        "price": price,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
        "created_by": ObjectId(created_by),
        "updated_by": ObjectId(updated_by)
    }
    result = pymongo.db.categories.insert_one(category)
    return pymongo.db.categories.find_one({"_id": result.inserted_id})

def update_category(category_id, data, user_id):
    data["updated_by"] = ObjectId(user_id)
    data["updated_at"] = datetime.utcnow()
    pymongo.db.categories.update_one({"_id": ObjectId(category_id)}, {"$set": data})
    return find_category_by_id(category_id)


def delete_category(category_id, user_id):
    data = {
        "updated_at": datetime.utcnow(),
        "updated_by": ObjectId(user_id)
    }
    pymongo.db.categories.update_one({"_id": ObjectId(category_id)}, {"$set": data})
    return pymongo.db.categories.delete_one({"_id": ObjectId(category_id)})

def find_category_by_id(category_id):
    try:
        return pymongo.db.categories.find_one({"_id": ObjectId(category_id)})
    except:
        return None

# ---------- Aggregations ----------

def get_categories_with_details():
    pipeline = [
       {
    "$lookup": {
      "from": "products",
      "localField": "product_id",
      "foreignField": "_id",
      "as": "product"
    }
  },
  {
    "$unwind" : {
      "path": "$product",
      "preserveNullAndEmptyArrays": True
    }
  },
  {
    "$lookup" : {
      "from": "users",
      "localField": "created_by",
      "foreignField": "_id",
      "as": "created_user"
    }
  },
  {
    "$unwind": {
      "path": "$created_user",
      "preserveNullAndEmptyArrays": True
    }
  },
  {
    "$lookup": {
      "from"    : "users",
      "localField": "updated_by",
      "foreignField": "_id",
      "as": "updated_user"
    }
  },
  {
    "$unwind": {
      "path": "$updated_user",
      "preserveNullAndEmptyArrays": True
        }
  },
  {
    "$project": {
      "_id": 1,
      "category_name": 1,
      "price": 1,
      "created_at": 1,
      "updated_at": 1,
      "product_id": 1,
      "product_name" : "$product.product_name",
      "created_by": {
        "$concat": [
          {
            "$ifNull": [
              "$created_user.first_name",
              ""
            ]
          },
          " ",
          {
            "$ifNull": [
              "$created_user.last_name",
              ""
            ]
          }
        ]
      },
      "updated_by" : {
        "$concat": [
          {
            "$ifNull": [
              "$updated_user.first_name",
              ""
            ]
          },
            " ",
          {
            "$ifNull": [
              "$updated_user.last_name",
              ""
            ]
          }
        ]
      }
    }
  }
    ]
    return list(pymongo.db.categories.aggregate(pipeline))

def get_category_with_details_by_id(category_id):
    pipeline = [
        {"$match": {"_id": ObjectId(category_id)}},
        {
    "$lookup": {
      "from": "products",
      "localField": "product_id",
      "foreignField": "_id",
      "as": "product"
    }
  },
  {
    "$unwind" : {
      "path": "$product",
      "preserveNullAndEmptyArrays": True
    }
  },
  {
    "$lookup"   : {
      "from": "users",
      "localField": "created_by",
      "foreignField": "_id",
      "as": "created_user"
    }
  },
  {
    "$unwind": {
      "path": "$created_user",
      "preserveNullAndEmptyArrays": True
    }
  },
  {
    "$lookup": {
      "from"    : "users",
      "localField": "updated_by",
      "foreignField": "_id",
      "as": "updated_user"
    }
  },
  {
    "$unwind": {
      "path": "$updated_user",
      "preserveNullAndEmptyArrays": True
        }
  },
  {
    "$project": {
      "_id": 1,
      "category_name": 1,
      "price": 1,
      "created_at": 1,
      "updated_at": 1,
      "product_id": 1,
      "product_name" : "$product.product_name",
      "created_by": {
        "$concat": [
          {
            "$ifNull": [
              "$created_user.first_name",
              ""
            ]
          },
          " ",
          {
            "$ifNull": [
              "$created_user.last_name",
              ""
            ]
          }
        ]
      },
      "updated_by" : {
        "$concat": [
          {
            "$ifNull": [
              "$updated_user.first_name",
              ""
            ]
          },
            " ",
          {
            "$ifNull": [
              "$updated_user.last_name",
              ""
            ]
          }
        ]
      }
    }
  }
    ]
    result = list(pymongo.db.categories.aggregate(pipeline))
    return result[0] if result else None
