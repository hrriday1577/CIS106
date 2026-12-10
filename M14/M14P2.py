# M14P2 - Student class that computes tuition owed
class Student:
    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code.upper()
        self.credits = credits

    def calc_tuition(self):
        if self.district_code == "I":
            return self.credits * 250.00
        else:
            return self.credits * 500.00


student_1 = Student("Hriday", "Patel", "I", 12)
student_2 = Student("Maria", "Lopez", "O", 9)

print(f"{'Name':<18}{'Code':>5}{'Credits':>9}{'Tuition':>12}")
for student in [student_1, student_2]:
    name = student.first_name + " " + student.last_name
    print(f"{name:<18}{student.district_code:>5}{student.credits:>9}"
          f"{student.calc_tuition():>12,.2f}")
