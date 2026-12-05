def grade(marks):
    if marks >= 90:
        return "A Grade"
    elif marks >= 75:
        return "B Grade"
    elif marks >= 60:
        return "C Grade"
    elif marks >= 40:
        return "D Grade"
    else:
        return "Fail"

print(grade(85))