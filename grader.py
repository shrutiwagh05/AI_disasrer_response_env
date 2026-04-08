def grade(score):
    if score > 0.7:
        return "Hard Passed"
    elif score > 0.4:
        return "Medium Passed"
    else:
        return "Easy Passed"