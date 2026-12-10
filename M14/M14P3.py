# M14P3 - Student class using a dictionary for district code rates
TUITION_RATES = {"I": 250.00, "O": 500.00, "X": 800.00, "G": 250.00}


class Student:
    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code.upper()
        self.credits = credits

    def calc_tuition(self):
        rate = TUITION_RATES.get(self.district_code, TUITION_RATES["O"])
        return self.credits * rate


students = [Student("Hriday", "Patel", "I", 12),
            Student("Maria", "Lopez", "O", 9),
            Student("Kenji", "Tanaka", "X", 15),
            Student("Sam", "Brooks", "G", 6)]

print(f"{'Name':<18}{'Code':>5}{'Credits':>9}{'Rate':>9}{'Tuition':>12}")
for student in students:
    name = student.first_name + " " + student.last_name
    rate = TUITION_RATES.get(student.district_code, TUITION_RATES["O"])
    print(f"{name:<18}{student.district_code:>5}{student.credits:>9}"
          f"{rate:>9,.2f}{student.calc_tuition():>12,.2f}")
