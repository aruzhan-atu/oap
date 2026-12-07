import sys
sys.stdout.reconfigure(encoding='utf-8')

def analyze_grades(grades):
    if not grades:
        return 0, 0, 0

    total = 0
    for grade in grades:
        total += grade

    average = total / len(grades)

    maximum = grades[0]
    for grade in grades:
        if grade > maximum:
            maximum = grade

    passed = 0
    for grade in grades:
        if grade >= 50:
            passed += 1

    return average, maximum, passed

grades = [85, 72, 90, 45, 60]

average, maximum, passed = analyze_grades(grades)

print("Орташа балл:", round(average, 2))
print("Ең жоғары балл:", maximum)
print("Өткен студенттер саны:", passed)
print("Студенттер саны:", len(grades))
