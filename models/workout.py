from datetime import date as date_cls

from sqlalchemy import CheckConstraint
from sqlalchemy.orm import validates

from extensions import db


class Workout(db.Model):
    """
    A single training session made up of any number of exercises, each
    tracked through a WorkoutExercise entry (sets/reps/duration).
    """

    __tablename__ = "workouts"

    __table_args__ = (
        # Table Constraint #1: a workout can't be logged for a future date.
        CheckConstraint("date <= CURRENT_DATE", name="ck_workouts_date_not_future"),
        # Table Constraint #2: keep notes bounded at the database level too.
        CheckConstraint(
            "notes IS NULL OR length(notes) <= 500", name="ck_workouts_notes_length"
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    notes = db.Column(db.String(500))

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="workout",
        cascade="all, delete-orphan",
    )

    # Convenience many-to-many view of the exercises in this workout.
    exercises = db.relationship(
        "Exercise",
        secondary="workout_exercises",
        back_populates="workouts",
        viewonly=True,
    )

    # --- Model Validations -------------------------------------------------

    @validates("date")
    def validate_date(self, key, value):
        """Model Validation #1: date is required and cannot be in the future."""
        if value is None:
            raise ValueError("Workout date is required.")
        if value > date_cls.today():
            raise ValueError("Workout date cannot be in the future.")
        return value

    @validates("notes")
    def validate_notes(self, key, value):
        """Model Validation #2: notes, if present, have a max length."""
        if value and len(value) > 500:
            raise ValueError("Notes must be 500 characters or fewer.")
        return value

    def __repr__(self):
        return f"<Workout {self.id} {self.date}>"
