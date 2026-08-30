from schemas import ExerciseSchema, WorkoutSchema, WorkoutExerciseSchema
exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)
from flask import Flask, make_response, request
from flask_migrate import Migrate

from models import db, Exercise, Workout, WorkoutExercise

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.json.compact = False

migrate = Migrate(app, db)
db.init_app(app)


# ========== WORKOUTS ==========

@app.get('/workouts')
def get_workouts():
    return make_response({"message": "GET /workouts - list all workouts"}, 200)


@app.get('/workouts/<int:id>')
def get_workout(id):
    return make_response({"message": f"GET /workouts/{id} - show one workout"}, 200)


@app.post('/workouts')
def create_workout():
    return make_response({"message": "POST /workouts - create a workout"}, 201)


@app.delete('/workouts/<int:id>')
def delete_workout(id):
    return make_response({"message": f"DELETE /workouts/{id}"}, 204)


# ========== EXERCISES ==========

@app.get('/exercises')
def get_exercises():
    return make_response({"message": "GET /exercises - list all exercises"}, 200)


@app.get('/exercises/<int:id>')
def get_exercise(id):
    return make_response({"message": f"GET /exercises/{id} - show one exercise"}, 200)


@app.post('/exercises')
def create_exercise():
    return make_response({"message": "POST /exercises - create an exercise"}, 201)


@app.delete('/exercises/<int:id>')
def delete_exercise(id):
    return make_response({"message": f"DELETE /exercises/{id}"}, 204)


# ========== WORKOUT EXERCISES (join) ==========

@app.post('/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises')
def add_exercise_to_workout(workout_id, exercise_id):
    return make_response({
        "message": f"POST /workouts/{workout_id}/exercises/{exercise_id}/workout_exercises"
    }, 201)


if __name__ == '__main__':
    app.run(port=5555, debug=True)