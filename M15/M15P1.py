# M15P1 - Manager class derived from the Employee class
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


class Manager(Employee):
    LONG_TERM_RATE = 0.40

    def calc_long_term_bonus(self):
        return self.pay * self.LONG_TERM_RATE


BONUS_RATE = 0.10

employees = [Employee("Corey", "Schafer", 50000),
             Employee("Test", "User", 60000)]
managers = [Manager("Sue", "Smith", 90000),
            Manager("John", "Davis", 110000)]

print("Employees")
print(f"{'Name':<16}{'Email':<28}{'Salary':>12}{'Bonus':>12}")
for emp in employees:
    print(f"{emp.fullname():<16}{emp.email:<28}{emp.pay:>12,.2f}"
          f"{emp.calc_bonus(BONUS_RATE):>12,.2f}")

print()
print("Managers")
print(f"{'Name':<16}{'Email':<28}{'Salary':>12}{'Bonus':>12}{'Long Term':>12}")
for mgr in managers:
    print(f"{mgr.fullname():<16}{mgr.email:<28}{mgr.pay:>12,.2f}"
          f"{mgr.calc_bonus(BONUS_RATE):>12,.2f}{mgr.calc_long_term_bonus():>12,.2f}")
