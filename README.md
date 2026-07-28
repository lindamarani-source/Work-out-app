# Workout Tracker API

## Project Description

A backend API for a workout tracking application used by personal trainers.
Trainers can build a reusable library of **Exercises** (e.g. "Push Up",
"Running") and organize them into **Workouts**. Each time an exercise is
added to a workout, the trainer records how it was performed — sets/reps
and/or a duration — via a **WorkoutExercise** entry.

### Data Model

- **Workout** — a training session on a given date, with optional notes.
- **Exercise** — a reusable exercise definition (name, category, whether
  equipment is needed). The same exercise can be reused across many
  workouts.
- **WorkoutExercise** — the join model connecting a `Workout` to an
  `Exercise`, carrying `sets`, `reps`, and/or `duration_seconds` for that
  specific pairing. A `Workout` has many `Exercise`s through
  `WorkoutExercise`, and vice versa.

### Validation

The app validates data at three levels:

| Layer | Where | Examples |
|---|---|---|
| **Table constraints** | `__table_args__` on each model | unique exercise name, category restricted to a fixed list, `sets`/`reps`/`duration_seconds` must be positive, at least one of `reps`/`duration_seconds` required |
| **Model validations** | `@validates` decorators | exercise name can't be blank, workout date can't be in the future, notes length capped, sets/reps/duration must be positive |
| **Schema validations** | Marshmallow `validate=...` / `@validates_schema` | required fields, string length ranges, `OneOf` category check, numeric ranges, "reps or duration required" cross-field check |

## Tools and Technologies

- Python 3.8+
- Flask
- Flask-SQLAlchemy / Flask-Migrate
- Marshmallow
- SQLite (default, via `SQLALCHEMY_DATABASE_URI`)
- Pipenv

## Installation Instructions

1. Clone the repo and move into it:

   ```bash
   git clone <your-repo-url>
   cd workout-tracker-api
   ```

2. Install dependencies with Pipenv and activate the virtual environment:

   ```bash
   pipenv install
   pipenv shell
   ```

3. Initialize the database and run migrations:

   ```bash
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```

4. Seed the database with example data:

   ```bash
   python seed.py
   ```

## Run Instructions

Start the development server:

```bash
flask run -p 5555
```

or

```bash
python app.py
```

The API will be available at `http://localhost:5555`.

## Project Structure

```
workout-tracker-api/
├── app.py                 # Application factory + entry point
├── config.py               # Configuration (database URI, etc.)
├── extensions.py           # Shared db / migrate instances
├── seed.py                  # Example data seeding script
├── models/
│   ├── workout.py
│   ├── exercise.py
│   └── workout_exercise.py
├── schemas/
│   ├── workout_schema.py
│   ├── exercise_schema.py
│   └── workout_exercise_schema.py
├── routes/
│   ├── workouts.py
│   └── exercises.py
├── Pipfile
└── README.md
```

## API Endpoints

All request/response bodies are JSON.

### Workouts

| Method | Endpoint | Description | Body |
|---|---|---|---|
| `GET` | `/workouts` | List all workouts | — |
| `GET` | `/workouts/<id>` | Get a single workout, including its exercises (with sets/reps/duration) | — |
| `POST` | `/workouts` | Create a workout | `{ "date": "2026-07-28", "notes": "optional" }` |
| `DELETE` | `/workouts/<id>` | Delete a workout (and its WorkoutExercise entries) | — |
| `POST` | `/workouts/<id>/exercises` | Add an existing exercise to this workout | `{ "exercise_id": 1, "sets": 3, "reps": 10 }` or `{ "exercise_id": 5, "duration_seconds": 60 }` |

### Exercises

| Method | Endpoint | Description | Body |
|---|---|---|---|
| `GET` | `/exercises` | List all exercises | — |
| `GET` | `/exercises/<id>` | Get a single exercise | — |
| `POST` | `/exercises` | Create an exercise | `{ "name": "Push Up", "category": "strength", "equipment_needed": false }` |
| `DELETE` | `/exercises/<id>` | Delete an exercise (and its WorkoutExercise entries) | — |

Valid `category` values: `strength`, `cardio`, `flexibility`, `balance`.

### Error Responses

Validation failures return `400` with a body like:

```json
{ "errors": { "name": ["Name must be between 2 and 100 characters."] } }
```

Missing resources return `404`:

```json
{ "error": "Workout 99 not found." }
```
