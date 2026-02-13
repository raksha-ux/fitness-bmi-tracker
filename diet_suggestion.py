def suggest_diet(bmi):
    if bmi < 18.5:
        return "Underweight - Increase protein & healthy calories."
    elif bmi < 25:
        return "Normal - Maintain balanced diet."
    else:
        return "Overweight - Focus on calorie deficit & cardio."