# Name: Yash Kumar Nirmalkar
# Roll Number (ERP): RU-25-11628
# Section: B
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def role(self):
        return "Employee"

    def display_info(self):
        print(f"{self.emp_id:<6}{self.name:<12}{self.department:<12}{self.role():<12}"
              f"{self.calculate_salary():>12,.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):                       # overridden
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus

    def role(self):
        return "Full-Time"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):                       # overridden
        return self.hourly_rate * self.hours_worked

    def role(self):
        return "Part-Time"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):                       # overridden
        return self.base_salary * self.attendance_pct / 100

    def role(self):
        return "Intern"


def main():
    staff = [
        FullTimeEmployee(101, "Dr. Sharma", "Physics", 60000, bonus=5000),
        FullTimeEmployee(102, "Prof. Iyer", "CS", 75000, 25, 12, 8000),
        PartTimeEmployee(201, "Neha", "Maths", 800, 60),
        PartTimeEmployee(202, "Karan", "English", 650, 45),
        Intern(301, "Riya", "CS", 12000, 92),
        Intern(302, "Imran", "Physics", 10000, 80),
    ]

    print("=" * 60)
    print(f"{'MONTHLY PAYROLL REPORT':^60}")
    print("=" * 60)
    print(f"{'ID':<6}{'Name':<12}{'Dept':<12}{'Type':<12}{'Salary':>12}")
    print("-" * 60)
    total = 0
    for emp in staff:                  # polymorphism: same call, different behaviour
        emp.display_info()
        total += emp.calculate_salary()
    print("-" * 60)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<36}{total:>24,.2f}")


if __name__ == "__main__":
    main()
