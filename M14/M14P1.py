# M14P1 - Employee class from the video with a bonus method
class Employee:
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + "." + last + "@company.com"

    def fullname(self):
        return f"{self.first} {self.last}"

    def calc_bonus(self, bonus_rate):
        return self.pay * bonus_rate


emp_1 = Employee("Corey", "Schafer", 50000)
emp_2 = Employee("Test", "User", 60000)

print(emp_1.email)
print(emp_2.email)
print(emp_1.fullname())
print(emp_2.fullname())
print()

bonus_rate = float(input("Enter the bonus rate (example 0.10 for 10%): "))
print()
print(f"{'Employee':<16}{'Salary':>12}{'Bonus':>12}")
print(f"{emp_1.fullname():<16}{emp_1.pay:>12,.2f}{emp_1.calc_bonus(bonus_rate):>12,.2f}")
print(f"{emp_2.fullname():<16}{emp_2.pay:>12,.2f}{emp_2.calc_bonus(bonus_rate):>12,.2f}")
