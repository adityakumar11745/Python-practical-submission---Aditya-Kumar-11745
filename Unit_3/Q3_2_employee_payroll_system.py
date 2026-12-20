# Name       : Aditya Kumar
# Roll No    : ERP : RU-25-11745
# Unit       : 3 - Object-Oriented Programming in Python
# Question   : 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<7}{self.name:<16}{self.department:<12}{self.__class__.__name__:<18}"


class FullTimeEmployee(Employee):
    HRA_RATE, DA_RATE = 0.20, 0.10

    def __init__(self, emp_id, name, department, base_salary, bonus=0.0):
        super().__init__(emp_id, name, department, base_salary)
        self.bonus = bonus

    def calculate_salary(self):
        hra = self.base_salary * self.HRA_RATE
        da = self.base_salary * self.DA_RATE
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        return super().display_info() + f"({self.hours_worked}h @ {self.hourly_rate}/h)"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = 1.0 if self.attendance_pct >= 90 else self.attendance_pct / 100
        return self.base_salary * factor

    def display_info(self):
        return super().display_info() + f"(attendance {self.attendance_pct}%)"


def main():
    staff = [
        FullTimeEmployee("E101", "Dr. R. Sharma", "CSE", 80000, bonus=10000),
        FullTimeEmployee("E102", "Prof. N. Verma", "Maths", 65000, bonus=5000),
        PartTimeEmployee("E201", "Anita Singh", "Physics", 800, 60),
        PartTimeEmployee("E202", "Mohit Jain", "English", 650, 45),
        Intern("E301", "Rohan Gupta", "CSE", 12000, 95),
        Intern("E302", "Sneha Patel", "Library", 10000, 72),
    ]

    print("=" * 82)
    print(f"{'MONTHLY PAYROLL REPORT':^82}")
    print("=" * 82)
    print(f"{'ID':<7}{'Name':<16}{'Dept':<12}{'Type':<18}{'Details':<19}{'Salary':>10}")
    print("-" * 82)
    total = 0
    for emp in staff:                                # polymorphism
        sal = emp.calculate_salary()
        total += sal
        info = emp.display_info()
        print(f"{info:<53}{'':<19}{sal:>10,.2f}" if len(info) < 53 else f"{info:<72}{sal:>10,.2f}")
    print("-" * 82)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<72}{total:>10,.2f}")

    by_type = {}
    for emp in staff:
        by_type[type(emp).__name__] = by_type.get(type(emp).__name__, 0) + emp.calculate_salary()
    print("\nBreakdown by category:")
    for k, v in by_type.items():
        print(f"  {k:<18}{v:>12,.2f}")


if __name__ == "__main__":
    main()
