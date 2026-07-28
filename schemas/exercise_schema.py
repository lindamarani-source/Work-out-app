from marshmallow import Schema, fields, validate

VALID_CATEGORIES = ("strength", "cardio", "flexibility", "balance")


class ExerciseSchema(Schema):
    id = fields.Integer(dump_only=True)

    # Schema Validation #1: name length must fall within a sane range.
    name = fields.String(
        required=True,
        validate=validate.Length(
            min=2, max=100, error="Name must be between 2 and 100 characters."
        ),
    )

    # Schema Validation #2: category must be one of the accepted values.
    category = fields.String(
        required=True,
        validate=validate.OneOf(
            VALID_CATEGORIES, error="Category must be one of: {choices}."
        ),
    )

    equipment_needed = fields.Boolean(load_default=False)


exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)
