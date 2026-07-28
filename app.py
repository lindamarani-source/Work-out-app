from flask import Flask

from config import Config
from extensions import db, migrate


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    # Import models so Flask-Migrate can see them, and register routes.
    from models import Workout, Exercise, WorkoutExercise  # noqa: F401
    from routes import workouts_bp, exercises_bp

    app.register_blueprint(workouts_bp)
    app.register_blueprint(exercises_bp)

    @app.get("/")
    def index():
        return {"message": "Workout Tracker API is running."}

    @app.errorhandler(404)
    def not_found(_error):
        return {"error": "Resource not found."}, 404

    return app


app = create_app()

if __name__ == "__main__":
    app.run(port=5555, debug=True)
