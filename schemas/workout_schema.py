from marshmallow import Schema, fields, validate


class WorkoutSchema(Schema):
    id = fields.Integer(dump_only=True)

    # Schema Validation #1: date is required and must parse as an ISO date.
    date = fields.Date(
        required=True, error_messages={"required": "Workout date is required."}
    )

    # Schema Validation #2: notes are capped in length.
    notes = fields.String(
        validate=validate.Length(
            max=500, error="Notes must be 500 characters or fewer."
        ),
        allow_none=True,
        load_default=None,
    )

    # Nested serialization: a workout's exercises (with sets/reps/duration)
    # are included when a single workout is dumped.
    workout_exercises = fields.Nested(
        "WorkoutExerciseSchema", many=True, dump_only=True, exclude=("workout_id",)
    )


workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True, exclude=("workout_exercises",))
