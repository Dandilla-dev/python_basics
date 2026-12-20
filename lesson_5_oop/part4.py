class Employee:
    def __init__(self, id, name, salary):
        self.id = id
        self.name = name
        self._salary = 0
        self.salary = salary

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, salary):
        if type(salary) in (int, float) and salary >= 0:
            self._salary = salary
        else:
            print("Invalid salary value")

    def __str__(self):
        return f"id {self.id} name: {self.name} salary: {self.salary}"

    def __repr__(self):
        return f"id {self.id} name: {self.name} salary: {self.salary}"


emp1 = Employee(100, "Name1", 30_000)
print(emp1)
emp1.salary = -100
print(emp1)
# emp1._salary = -100
# print(emp1)

# print(emp1.salary(-100))
# print(emp1)

emp2 = Employee(100, "Name1", -30_000)
print(emp2)

print(emp1.salary)
