from flask import Flask, make_response, request
from flask_migrate import Migrate
from marshmallow import ValidationError

from .models import db, Exercise, Workout, WorkoutExercise
from .schemas import (
    ExerciseSchema, WorkoutSchema, WorkoutExerciseSchema
)


def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.json.compact = False

    db.init_app(app)
    Migrate(app, db)

    # Schema instances
    exercise_schema = ExerciseSchema()
    exercises_schema = ExerciseSchema(many=True)

    workout_schema = WorkoutSchema()
    workouts_schema = WorkoutSchema(many=True)

    workout_exercise_schema = WorkoutExerciseSchema()
    workout_exercises_schema = WorkoutExerciseSchema(many=True)

    @app.get('/')
    def index():
        return make_response({
            'message': 'Workout API',
            'endpoints': {
                'workouts': '/workouts',
                'workout_by_id': '/workouts/<id>',
                'exercises': '/exercises',
                'exercise_by_id': '/exercises/<id>',
                'add_exercise_to_workout': '/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises'
            }
        }, 200)

    @app.get('/favicon.ico')
    def favicon():
        return '', 204

    # ========== WORKOUTS ==========
    @app.get('/workouts')
    def get_workouts():
        workouts = Workout.query.all()
        return make_response(workouts_schema.dump(workouts), 200)

    @app.get('/workouts/<int:id>')
    def get_workout(id):
        workout = Workout.query.filter_by(id=id).first()
        if not workout:
            return make_response({'error': 'Workout not found'}, 404)

        data = workout_schema.dump(workout)
        data['workout_exercises'] = workout_exercises_schema.dump(workout.workout_exercises)
        return make_response(data, 200)

    @app.post('/workouts')
    def create_workout():
        try:
            data = request.get_json()
            workout = workout_schema.load(data)
            db.session.add(workout)
            db.session.commit()
            return make_response(workout_schema.dump(workout), 201)
        except ValidationError as err:
            return make_response(err.messages, 400)
        except Exception as e:
            return make_response({'error': str(e)}, 400)

    @app.delete('/workouts/<int:id>')
    def delete_workout(id):
        workout = Workout.query.filter_by(id=id).first()
        if not workout:
            return make_response({'error': 'Workout not found'}, 404)

        db.session.delete(workout)
        db.session.commit()
        return make_response({}, 204)

    # ========== EXERCISES ==========
    @app.get('/exercises')
    def get_exercises():
        exercises = Exercise.query.all()
        return make_response(exercises_schema.dump(exercises), 200)

    @app.get('/exercises/<int:id>')
    def get_exercise(id):
        exercise = Exercise.query.filter_by(id=id).first()
        if not exercise:
            return make_response({'error': 'Exercise not found'}, 404)

        data = exercise_schema.dump(exercise)
        data['workouts'] = workouts_schema.dump(exercise.workouts)
        return make_response(data, 200)

    @app.post('/exercises')
    def create_exercise():
        try:
            data = request.get_json()
            exercise = exercise_schema.load(data)
            db.session.add(exercise)
            db.session.commit()
            return make_response(exercise_schema.dump(exercise), 201)
        except ValidationError as err:
            return make_response(err.messages, 400)
        except Exception as e:
            return make_response({'error': str(e)}, 400)

    @app.delete('/exercises/<int:id>')
    def delete_exercise(id):
        exercise = Exercise.query.filter_by(id=id).first()
        if not exercise:
            return make_response({'error': 'Exercise not found'}, 404)

        db.session.delete(exercise)
        db.session.commit()
        return make_response({}, 204)

    # ========== ADD EXERCISE TO WORKOUT ==========
    @app.post('/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises')
    def add_exercise_to_workout(workout_id, exercise_id):
        workout = Workout.query.filter_by(id=workout_id).first()
        exercise = Exercise.query.filter_by(id=exercise_id).first()

        if not workout:
            return make_response({'error': 'Workout not found'}, 404)
        if not exercise:
            return make_response({'error': 'Exercise not found'}, 404)

        try:
            data = request.get_json() or {}
            data['workout_id'] = workout_id
            data['exercise_id'] = exercise_id

            workout_exercise = workout_exercise_schema.load(data)
            db.session.add(workout_exercise)
            db.session.commit()
            return make_response(workout_exercise_schema.dump(workout_exercise), 201)
        except ValidationError as err:
            return make_response(err.messages, 400)
        except Exception as e:
            return make_response({'error': str(e)}, 400)

    return app


app = create_app()


if __name__ == '__main__':
    app.run(port=5555, debug=True)