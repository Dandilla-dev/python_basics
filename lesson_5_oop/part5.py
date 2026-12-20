class Employee:
    def __init__(self, id, name, salary):
        self.id = id
        self.name = name
        self.__salary = 0
        self.salary = salary #_Employee_salary

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, salary):
        if type(salary) in (int, float) and salary >= 0:
            self.__salary = salary
        else:
            print("Invalid salary value")

    def __str__(self):
        return f"id: {self.id} name: {self.name} salary: {self.__salary}"

    def __repr__(self):
        return f"id: {self.id} name: {self.name} salary: {self.__salary}"


emp1 = Employee(100, "Name1", 30_000)
print(emp1)

print(emp1._Employee__salary)
emp1.salary = -100
print(emp1)