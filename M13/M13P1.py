# M13P1 - Dictionary of student names and grades with class average
student_grades = {"Baker": 89.5, "Jones": 79.7, "Smith": 92.4, "Davis": 85.6,
                  "Michaels": 95.5, "Patel": 88.0, "Garcia": 73.2,
                  "Nguyen": 91.8, "Wilson": 67.5, "Lopez": 84.3}

print(f"{'Student':<14}{'Grade':>8}")
print("-" * 22)

total = 0.0
for name in student_grades:
    print(f"{name:<14}{student_grades[name]:>8.1f}")
    total = total + student_grades[name]

class_average = total / len(student_grades)
print("-" * 22)
print(f"{'Class average':<14}{class_average:>8.1f}")
