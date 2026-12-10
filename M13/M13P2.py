# M13P2 - Dictionary with a list of three grades per student
def calc_student_averages(grades):
    averages = []
    for name in grades:
        scores = grades[name]
        average = (scores[0] + scores[1] + scores[2]) / 3
        averages.append([name, average])
    return averages


def calc_grade_averages(grades):
    totals = [0.0, 0.0, 0.0]
    for name in grades:
        for i in range(0, 3):
            totals[i] = totals[i] + grades[name][i]
    class_averages = []
    for i in range(0, 3):
        class_averages.append(totals[i] / len(grades))
    return class_averages


student_grades = {"Baker": [89.5, 92.0, 85.0],
                  "Jones": [79.7, 74.5, 81.0],
                  "Smith": [92.4, 88.0, 95.5],
                  "Davis": [85.6, 90.0, 78.5],
                  "Michaels": [95.5, 97.0, 93.0],
                  "Patel": [88.0, 84.5, 91.0],
                  "Garcia": [73.2, 80.0, 76.5],
                  "Nguyen": [91.8, 89.5, 94.0],
                  "Wilson": [67.5, 72.0, 70.5],
                  "Lopez": [84.3, 86.0, 82.5]}

student_averages = calc_student_averages(student_grades)
class_averages = calc_grade_averages(student_grades)

print(f"{'Student':<12}{'Grade 1':>9}{'Grade 2':>9}{'Grade 3':>9}{'Average':>10}")
print("-" * 49)
for i in range(0, len(student_averages)):
    name = student_averages[i][0]
    scores = student_grades[name]
    print(f"{name:<12}{scores[0]:>9.1f}{scores[1]:>9.1f}{scores[2]:>9.1f}"
          f"{student_averages[i][1]:>10.1f}")
print("-" * 49)
print(f"{'Class avg':<12}{class_averages[0]:>9.1f}{class_averages[1]:>9.1f}"
      f"{class_averages[2]:>9.1f}")
