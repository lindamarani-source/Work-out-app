from marshmallow import Schema, fields, validate, validates_schema, ValidationError


class WorkoutExerciseSchema(Schema):
    id = fields.Integer(dump_only=True)
    workout_id = fields.Integer(dump_only=True)
    exercise_id = fields.Integer(required=True)

    # Schema Validation #1: sets/reps/duration must be positive when given.
    sets = fields.Integer(
        validate=validate.Range(min=1, error="Sets must be at least 1."),
        allow_none=True,
        load_default=None,
    )
    reps = fields.Integer(
        validate=validate.Range(min=1, error="Reps must be at least 1."),
        allow_none=True,
        load_default=None,
    )
    duration_seconds = fields.Integer(
        validate=validate.Range(min=1, error="Duration must be at least 1 second."),
        allow_none=True,
        load_default=None,
    )

    exercise = fields.Nested("ExerciseSchema", dump_only=True)

    # Schema Validation #2: at least one of reps/duration must be supplied,
    # mirroring the equivalent table + model validations.
    @validates_schema
    def validate_reps_or_duration(self, data, **kwargs):
        if not data.get("reps") and not data.get("duration_seconds"):
            raise ValidationError(
                "Either reps or duration_seconds must be provided.",
                field_name="reps",
            )


workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)
