from datetime import date, timedelta

from app import app
from extensions import db
from models import Workout, Exercise, WorkoutExercise


def seed():
    with app.app_context():
        print("Clearing existing data...")
        WorkoutExercise.query.delete()
        Exercise.query.delete()
        Workout.query.delete()
        db.session.commit()

        print("Seeding exercises...")
        push_up = Exercise(name="Push Up", category="strength", equipment_needed=False)
        squat = Exercise(name="Squat", category="strength", equipment_needed=False)
        plank = Exercise(name="Plank", category="strength", equipment_needed=False)
        running = Exercise(name="Running", category="cardio", equipment_needed=False)
        hamstring_stretch = Exercise(
            name="Hamstring Stretch", category="flexibility", equipment_needed=False
        )
        db.session.add_all([push_up, squat, plank, running, hamstring_stretch])
        db.session.commit()

        print("Seeding workouts...")
        leg_day = Workout(
            date=date.today() - timedelta(days=2), notes="Lower body focus."
        )
        full_body = Workout(
            date=date.today() - timedelta(days=1), notes="Full body circuit."
        )
        cardio_day = Workout(date=date.today(), notes="Endurance training.")
        db.session.add_all([leg_day, full_body, cardio_day])
        db.session.commit()

        print("Adding exercises to workouts...")
        db.session.add_all(
            [
                WorkoutExercise(workout=leg_day, exercise=squat, sets=4, reps=12),
                WorkoutExercise(
                    workout=leg_day, exercise=hamstring_stretch, duration_seconds=60
                ),
                WorkoutExercise(workout=full_body, exercise=push_up, sets=3, reps=15),
                WorkoutExercise(workout=full_body, exercise=squat, sets=3, reps=10),
                WorkoutExercise(
                    workout=full_body, exercise=plank, duration_seconds=45
                ),
                WorkoutExercise(
                    workout=cardio_day, exercise=running, duration_seconds=1800
                ),
            ]
        )
        db.session.commit()

        print("Seeding complete!")


if __name__ == "__main__":
    seed()
