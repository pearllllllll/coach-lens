from models import Exercise, Day, Program
from checks import check_program

def test_sets_per_muscle():
    program = Program(

        body_weight_lb=135.5,
        program_duration_weeks=16,
        protein_g=120,

        days = [
            Day(
            name="lower",
            exercises = [
                Exercise(exercise_name="romanian deadlift", primary_muscle="glutes", secondary_muscle=["hamstrings"], sets=3, reps="8-10", weight_lb=125),
                Exercise(exercise_name="barbell squat", primary_muscle="quads", secondary_muscle=["glutes"], sets=3, reps="8-10", weight_lb=150),
            ]),
            Day(
            name="lower2",
            exercises = [
                Exercise(exercise_name="walking lunge", primary_muscle="quads", secondary_muscle=["glutes"], sets=3, reps="10-12", weight_lb=30),
                Exercise(exercise_name="deadlift", primary_muscle="quads", secondary_muscle=["glutes"], sets=3, reps="6-8", weight_lb=200),
            ]),
        ]  
    )
    result=check_program(program)
    assert result["primary"] == {"quads": 9, "glutes": 3}
    assert result["secondary"] == {"glutes": 9, "hamstrings": 3}
    
    