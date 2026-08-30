from marshmallow import Schema, fields, validates, ValidationError, validates_schema
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from .models import db, Exercise, Workout, WorkoutExercise


class ExerciseSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Exercise
        load_instance = True
        sqla_session = db.session

    name = fields.String(required=True)
    category = fields.String(required=True)
    equipment_needed = fields.Boolean(required=True)

    @validates('name')
    def validate_name(self, value):
        if not value or len(value.strip()) < 2:
            raise ValidationError("Name must be at least 2 characters long.")


class WorkoutSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Workout
        load_instance = True
        sqla_session = db.session

    date = fields.Date(required=True)
    duration_minutes = fields.Integer(required=True)
    notes = fields.String(allow_none=True)

    @validates('duration_minutes')
    def validate_duration(self, value):
        if value is None or value <= 0:
            raise ValidationError("Duration must be greater than 0 minutes.")


class WorkoutExerciseSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = WorkoutExercise
        load_instance = True
        sqla_session = db.session
        include_fk = True

    reps = fields.Integer(allow_none=True)
    sets = fields.Integer(allow_none=True)
    duration_seconds = fields.Integer(allow_none=True)

    @validates('reps')
    def validate_reps(self, value):
        if value is not None and value <= 0:
            raise ValidationError("Reps must be greater than 0.")

    @validates('sets')
    def validate_sets(self, value):
        if value is not None and value <= 0:
            raise ValidationError("Sets must be greater than 0.")