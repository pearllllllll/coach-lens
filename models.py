from pydantic import BaseModel
from typing import Literal #type hint that limits the field choices

Muscle_group = Literal["lats", "upper back", "rear delts", "lower back", "side delts", "front delts", "chest", "triceps", "biceps", "forearm", "core", "quads", "glutes", "hamstrings", "calves"]

class Exercise(BaseModel):
    exercise_name: str
    primary_muscle: Muscle_group
    secondary_muscles: list[Muscle_group] = []
    sets: int
    reps: str
    weight_lb: float | None = None

class Day(BaseModel):
    name: str
    exercises: list[Exercise]

class Program(BaseModel):
    body_weight_lb: float
    program_duration_weeks: int
    protein_g: int
    days: list[Day]



