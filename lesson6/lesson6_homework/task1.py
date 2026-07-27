class Employee:
    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.salary = salary

    def get_info(self):
        return f"{self.name} works as {self.position} and earns {self.salary}"
emp1 = Employee("Valentine", "QA Middle", "16000 ₪")
emp2 = Employee("Alex", "QA Junior", "11000 ₪")
print(emp1.get_info())
print(emp2.get_info())