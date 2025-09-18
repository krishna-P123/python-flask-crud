from marshmallow import Schema, fields, validate

class UserRegisterSchema(Schema):
    first_name = fields.Str(required=True)
    last_name = fields.Str(required=True)
    email = fields.Email(required=True)
    password = fields.Str(required=True)
    role = fields.Str(validate=validate.OneOf(["admin", "user"]))
      

class UserLoginSchema(Schema):
    email = fields.Email(required=True)
    password = fields.Str(required=True)
