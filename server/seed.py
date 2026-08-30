#!/usr/bin/env python3

from datetime import date
from .app import app
from .models import db, Exercise, Workout, WorkoutExercise

with app.app_context():
    # Clear existing data
    print("Clearing database...")
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    # Create Exercises
    print("Creating exercises...")
    push_ups = Exercise(name="Push-ups", category="Strength", equipment_needed=False)
    squats = Exercise(name="Squats", category="Strength", equipment_needed=False)
    running = Exercise(name="Running", category="Cardio", equipment_needed=False)
    bench_press = Exercise(name="Bench Press", category="Strength", equipment_needed=True)
    planks = Exercise(name="Planks", category="Core", equipment_needed=False)

    db.session.add_all([push_ups, squats, running, bench_press, planks])
    db.session.commit()

    # Create Workouts
    print("Creating workouts...")
    workout1 = Workout(
        date=date(2025, 3, 10),
        duration_minutes=45,
        notes="Upper body focus"
    )
    workout2 = Workout(
        date=date(2025, 3, 12),
        duration_minutes=30,
        notes="Quick cardio session"
    )
    workout3 = Workout(
        date=date(2025, 3, 15),
        duration_minutes=60,
        notes="Full body day"
    )

    db.session.add_all([workout1, workout2, workout3])
    db.session.commit()

    # Create WorkoutExercises (join records)
    print("Creating workout_exercises...")
    we1 = WorkoutExercise(workout=workout1, exercise=push_ups, reps=15, sets=3)
    we2 = WorkoutExercise(workout=workout1, exercise=bench_press, reps=8, sets=4)
    we3 = WorkoutExercise(workout=workout2, exercise=running, duration_seconds=1800)
    we4 = WorkoutExercise(workout=workout3, exercise=squats, reps=12, sets=4)
    we5 = WorkoutExercise(workout=workout3, exercise=planks, duration_seconds=60, sets=3)
    we6 = WorkoutExercise(workout=workout3, exercise=push_ups, reps=20, sets=3)

    db.session.add_all([we1, we2, we3, we4, we5, we6])
    db.session.commit()

    print("Seeding complete!")