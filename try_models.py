from models import Exercise, Day, Program

chin_up = Exercise(exercise_name="Lat Pulldown", primary_muscle="lats", secondary_muscles=["biceps"], sets=4, reps="10", weight_lb=120)
print(chin_up)

db_curl = Exercise(exercise_name="Dumbell Curl", primary_muscle="biceps", sets=4, reps="10", weight_lb=120)
print(db_curl)

leg_curl = Exercise(exercise_name="Leg Curl", primary_muscle="hamstrings", sets=4, reps="10", weight_lb=120)