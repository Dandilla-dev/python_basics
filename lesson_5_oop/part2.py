class Employee:
    def __init__(self, id, name, salary):
        self.id = id
        self.name = name
        self._salary = salary

    def __str__(self):
        return f"id {self.id} name: {self.name} salary: {self._salary}"

    def __repr__(self):
        return f"id {self.id} name: {self.name} salary: {self._salary}"


emp1 = Employee(100, "Name1", 30_000)
print(emp1)
emp1._salary = -100
print(emp1)