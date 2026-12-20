class Employee:
    def __init__(self, id, name, salary):
        self.id = id
        self.name = name
        self.salary = salary

    def __str__(self):
        return f"id {self.id} name: {self.name} salary: {self.salary}"

    def __repr__(self):
        return f"id {self.id} name: {self.name} salary: {self.salary}"

emp1 = Employee(100, "Name1", 30_000)
print(emp1)
emp1.salary = -100
print(emp1)