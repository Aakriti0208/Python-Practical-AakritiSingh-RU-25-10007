# Name: Aakriti Singh | Roll No: RU-25-10007 | Unit: 3 | Question: 3.2
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<12}{self.department:<10}{self.__class__.__name__:<20}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        return self.base_salary * (1 + (self.hra_pct + self.da_pct) / 100) + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        return self.base_salary * (self.attendance_pct / 100)


staff = [
    FullTimeEmployee(101, "Anita", "CSE", 50000, 20, 10, 5000),
    FullTimeEmployee(102, "Rahul", "Maths", 45000, 18, 8, 3000),
    PartTimeEmployee(201, "Kiran", "Physics", 500, 80),
    PartTimeEmployee(202, "Sana", "CSE", 600, 60),
    Intern(301, "Vikram", "CSE", 10000, 90),
    Intern(302, "Neha", "Maths", 8000, 75),
]

print("=== MONTHLY PAYROLL REPORT ===")
print(f"{'ID':<6}{'Name':<12}{'Dept':<10}{'Type':<20}{'Salary':>12}")
print("-" * 60)
total = 0
for e in staff:                       # polymorphism: same call, different behaviour
    sal = e.calculate_salary()
    total += sal
    print(f"{e.display_info()}{sal:>12,.2f}")
print("-" * 60)
print(f"{'TOTAL EXPENDITURE':<48}{total:>12,.2f}")
