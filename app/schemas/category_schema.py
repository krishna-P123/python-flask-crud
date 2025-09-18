from marshmallow import Schema, fields

class CategorySchema(Schema):
    category_name = fields.Str(required=True)
    product_id = fields.Str(required=True)   # Reference to Product
    price = fields.Float(required=True)
