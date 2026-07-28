from sqlalchemy import CheckConstraint
from sqlalchemy.orm import validates

from extensions import db


class WorkoutExercise(db.Model):
    """
    Join table (as a full model, not a bare association table) recording
    that a given Exercise was performed as part of a given Workout, along
    with how it was performed: sets/reps and/or a duration.
    """

    __tablename__ = "workout_exercises"

    __table_args__ = (
        # Table Constraint #1: sets, if provided, must be positive.
        CheckConstraint("sets IS NULL OR sets > 0", name="ck_we_sets_positive"),
        # Table Constraint #2: reps, if provided, must be positive.
        CheckConstraint("reps IS NULL OR reps > 0", name="ck_we_reps_positive"),
        # Table Constraint #3: duration, if provided, must be positive.
        CheckConstraint(
            "duration_seconds IS NULL OR duration_seconds > 0",
            name="ck_we_duration_positive",
        ),
        # Table Constraint #4: every entry needs *some* way to measure it -
        # either a rep count or a duration.
        CheckConstraint(
            "reps IS NOT NULL OR duration_seconds IS NOT NULL",
            name="ck_we_reps_or_duration_required",
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey("workouts.id"), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey("exercises.id"), nullable=False)
    sets = db.Column(db.Integer)
    reps = db.Column(db.Integer)
    duration_seconds = db.Column(db.Integer)

    workout = db.relationship("Workout", back_populates="workout_exercises")
    exercise = db.relationship("Exercise", back_populates="workout_exercises")

    # --- Model Validations -------------------------------------------------

    @validates("sets")
    def validate_sets(self, key, value):
        """Model Validation #1: sets must be positive when present."""
        if value is not None and value <= 0:
            raise ValueError("Sets must be a positive number.")
        return value

    @validates("reps")
    def validate_reps(self, key, value):
        """Model Validation #2: reps must be positive when present."""
        if value is not None and value <= 0:
            raise ValueError("Reps must be a positive number.")
        return value

    @validates("duration_seconds")
    def validate_duration_seconds(self, key, value):
        """Model Validation #3: duration must be positive when present."""
        if value is not None and value <= 0:
            raise ValueError("Duration must be a positive number of seconds.")
        return value

    def __repr__(self):
        return (
            f"<WorkoutExercise workout={self.workout_id} "
            f"exercise={self.exercise_id}>"
        )
