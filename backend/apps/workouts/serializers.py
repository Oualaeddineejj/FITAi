from rest_framework import serializers

from apps.exercises.serializers import ExerciseSerializer
from .models import (
    TrainingProgram, Workout, WorkoutExercise, WorkoutPerformance, WorkoutSession,
)


class WorkoutExerciseSerializer(serializers.ModelSerializer):
    exercise_detail = ExerciseSerializer(source="exercise", read_only=True)

    class Meta:
        model = WorkoutExercise
        fields = ["id", "exercise", "exercise_detail", "order", "sets", "reps",
                  "rest_s", "target_weight", "notes"]


class WorkoutSerializer(serializers.ModelSerializer):
    items = WorkoutExerciseSerializer(many=True, read_only=True)

    class Meta:
        model = Workout
        fields = ["id", "name", "objective", "level", "estimated_duration_min",
                  "program", "order_in_program", "items"]


class TrainingProgramSerializer(serializers.ModelSerializer):
    workouts = WorkoutSerializer(many=True, read_only=True)

    class Meta:
        model = TrainingProgram
        fields = ["id", "name", "description", "goal_type", "level", "duration_weeks",
                  "sessions_per_week", "is_published", "is_public", "owner", "workouts"]
        read_only_fields = ["owner"]


class WorkoutPerformanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkoutPerformance
        fields = ["id", "session", "workout_exercise", "set_number", "reps_done",
                  "weight_used", "rest_taken_s", "is_completed"]


class WorkoutSessionSerializer(serializers.ModelSerializer):
    performances = WorkoutPerformanceSerializer(many=True, read_only=True)

    class Meta:
        model = WorkoutSession
        fields = ["id", "workout", "status", "started_at", "completed_at",
                  "total_duration_s", "estimated_calories", "estimated_volume",
                  "notes", "performances", "created_at"]
        read_only_fields = ["estimated_volume"]
