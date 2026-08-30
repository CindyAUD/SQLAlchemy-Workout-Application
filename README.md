# Workout API

## Project Description
This project is a Flask-based REST API for managing workouts and exercises. It allows users to create, fetch, and delete workout records, manage exercise records, and associate exercises with workouts including reps, sets, and duration data.

The API uses:
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Marshmallow
- SQLite

## Installation

1. Open a terminal in the project root.
2. Install the project dependencies with Pipenv:

```bash
pipenv install
```

3. Activate the virtual environment:

```bash
pipenv shell
```

4. Initialize the database if needed:

```bash
flask db init
```

5. Generate a migration:

```bash
flask db migrate -m "Initial migration"
```

6. Apply the migration to create the database tables:

```bash
flask db upgrade
```

7. Seed the database with sample workout and exercise data:

```bash
python server/seed.py
```

## Running the Application

From the project root, start the development server:

```bash
flask --app server.app run --debug
```

Or use the Flask app entry point directly:

```bash
python server/app.py
```

The app will run locally at:

```text
http://127.0.0.1:5000
```

## API Endpoints

### Root
- `GET /`
  - Returns a JSON message describing the API and available endpoints.

### Workouts
- `GET /workouts`
  - Returns all workouts.

- `GET /workouts/<id>`
  - Returns one workout by ID.
  - Includes nested `workout_exercises` data.

- `POST /workouts`
  - Creates a new workout.
  - Expected JSON example:

```json
{
  "date": "2025-03-20",
  "duration_minutes": 45,
  "notes": "Upper body day"
}
```

- `DELETE /workouts/<id>`
  - Deletes a workout by ID.

### Exercises
- `GET /exercises`
  - Returns all exercises.

- `GET /exercises/<id>`
  - Returns one exercise by ID.
  - Includes related workouts.

- `POST /exercises`
  - Creates a new exercise.
  - Expected JSON example:

```json
{
  "name": "Deadlift",
  "category": "Strength",
  "equipment_needed": true
}
```

- `DELETE /exercises/<id>`
  - Deletes an exercise by ID.

### Workout Exercise Links
- `POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises`
  - Adds an exercise to a workout with optional reps, sets, and duration information.
  - Expected JSON example:

```json
{
  "reps": 12,
  "sets": 3,
  "duration_seconds": 90
}
```

## Example API Requests

### Get all workouts

```bash
curl http://127.0.0.1:5000/workouts
```

### Get a single workout

```bash
curl http://127.0.0.1:5000/workouts/1
```

### Create a workout

```bash
curl -X POST http://127.0.0.1:5000/workouts \
  -H "Content-Type: application/json" \
  -d '{
    "date": "2026-08-30",
    "duration_minutes": 40,
    "notes": "Evening workout"
  }'
```

### Get all exercises

```bash
curl http://127.0.0.1:5000/exercises
```

### Create an exercise

```bash
curl -X POST http://127.0.0.1:5000/exercises \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Lunges",
    "category": "Legs",
    "equipment_needed": false
  }'
```

### Add an exercise to a workout

```bash
curl -X POST http://127.0.0.1:5000/workouts/1/exercises/1/workout_exercises \
  -H "Content-Type: application/json" \
  -d '{
    "reps": 12,
    "sets": 3,
    "duration_seconds": 90
  }'
```

## Notes
- The app uses SQLite by default.
- The database file is created in the project when migrations are run.
- Seed data can be used to quickly test the API without manually creating records.
