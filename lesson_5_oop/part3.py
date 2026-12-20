class Employee:
    def __init__(self, id, name, salary):
        self.id = id
        self.name = name
        self._salary = 0
        self.set_salary(salary)

    def set_salary(self, salary):
        if type(salary) not in (int, float) or salary < 0:
            return False
        self._salary = salary
        return True

    def get_salary(self):
        return self._salary

    def __str__(self):
        return f"id {self.id} name: {self.name} salary: {self.get_salary()}"

    def __repr__(self):
        return f"id {self.id} name: {self.name} salary: {self.get_salary()}"


emp1 = Employee(100, "Name1", 30_000)
print(emp1)
# emp1._salary = -100
# print(emp1)

print(emp1.set_salary(-100))
print(emp1)

emp2 = Employee(100, "Name1", -30_000)
print(emp2)