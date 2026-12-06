from marshmallow import Schema, fields, validate

from .book import BookSchema


class AuthorSchema(Schema):
    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=2, max=100))
    email = fields.Email(required=True)
    books = fields.Nested(BookSchema, many=True, dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class AuthorUpdateSchema(Schema):
    name = fields.String(validate=validate.Length(min=2, max=100))
    email = fields.Email()