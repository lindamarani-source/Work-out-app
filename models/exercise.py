from sqlalchemy import CheckConstraint, UniqueConstraint
from sqlalchemy.orm import validates

from extensions import db

VALID_CATEGORIES = ("strength", "cardio", "flexibility", "balance")


class Exercise(db.Model):
    """
    A reusable exercise (e.g. "Push Up", "Running") that can be attached
    to any number of workouts through the WorkoutExercise join table.
    """

    __tablename__ = "exercises"

    __table_args__ = (
        # Table Constraint #1: no two exercises may share a name.
        UniqueConstraint("name", name="uq_exercises_name"),
        # Table Constraint #2: category is restricted to a fixed set of values.
        CheckConstraint(
            "category IN ('strength', 'cardio', 'flexibility', 'balance')",
            name="ck_exercises_category_valid",
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(20), nullable=False)
    equipment_needed = db.Column(db.Boolean, nullable=False, default=False)

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="exercise",
        cascade="all, delete-orphan",
    )

    # Convenience many-to-many view of the workouts this exercise appears in.
    workouts = db.relationship(
        "Workout",
        secondary="workout_exercises",
        back_populates="exercises",
        viewonly=True,
    )

    # --- Model Validations -------------------------------------------------

    @validates("name")
    def validate_name(self, key, value):
        """Model Validation #1: name must be a non-empty, reasonably sized string."""
        if not value or not value.strip():
            raise ValueError("Exercise name cannot be empty.")
        if len(value.strip()) > 100:
            raise ValueError("Exercise name must be 100 characters or fewer.")
        return value.strip()

    @validates("category")
    def validate_category(self, key, value):
        """Model Validation #2: category must be one of the known categories."""
        if value not in VALID_CATEGORIES:
            raise ValueError(
                f"Category must be one of: {', '.join(VALID_CATEGORIES)}."
            )
        return value

    def __repr__(self):
        return f"<Exercise {self.id} {self.name}>"
