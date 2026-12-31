class Employee:

    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary
        self.overtime_hours = []

    def add_overtime(self, hours):
        if hours > 0:
            self.overtime_hours.append(hours)
            print("Ezafe kari ba movafaghiat sabt shod.")
        else:
            print("Tedad saat bayad mosbat bashad!")

    def calculate_total_pay(self):
        total_overtime = sum(self.overtime_hours) * 50000
        return self.salary + total_overtime

    def __str__(self):
        return (
            f"Employee Name: {self.name}, "
            f"Final Salary: {self.calculate_total_pay()}"
        )

    def __gt__(self, other):
        return self.calculate_total_pay() > other.calculate_total_pay()


employee1 = Employee(101, "Ali", 15000000)
employee2 = Employee(102, "Sara", 18000000)

employee1.add_overtime(2)
employee1.add_overtime(3)
employee1.add_overtime(1)

employee2.add_overtime(4)
employee2.add_overtime(2)

print("\nEtelaate Karmand 1:")
print(employee1)

print("\nEtelaate Karmand 2:")
print(employee2)

print("\nMoghayese Hoghoogh:")
if employee1 > employee2:
    print("Hoghooghe Karmand 1 Bishtar Ast.")
elif employee2 > employee1:
    print("Hoghooghe Karmand 2 Bishtar Ast.")
else:
    print("Hoghooghe Har Do Karmand Barabar Ast.")