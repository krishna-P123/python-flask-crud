from marshmallow import Schema, fields

class ProductSchema(Schema):
    product_name = fields.Str(required=True)
    description = fields.Str()
    price = fields.Float(required=True)
    brand = fields.Str(required=True)
    quantity = fields.Int(required=True)
