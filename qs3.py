def bonus_calculator(func):
    def wrapper(self):
        salary = func(self)
        if isinstance(self, Manager) and self.team_size > 10:
            return int(salary * 1.1)
        return salary

    return wrapper


class Employee:
    def __init__(self, name: str, salary: int):
        if not isinstance(name, str):
            raise TypeError("u should enter a str")
        if not (isinstance(salary, int) and salary >= 0):
            raise ValueError("u should enter a positive int")
        self.name=name
        self.salary=salary

    @bonus_calculator
    def get_salary_with_bonus(self):
        return self.salary


class Manager(Employee):
    def __init__(self, name: str, salary: int, team_size: int):
        super().__init__(name, salary)
        if not (isinstance(team_size, int) and team_size >= 0):
            raise ValueError("u should enter a positive int")
        self.team_size = team_size

    @bonus_calculator
    def get_salary_with_bonus(self):
        return self.salary


employee1 = Employee("romina", 5000)
manager1 = Manager("Sina", 8000, 9)
manager2 = Manager("reza", 9000, 19)
print(employee1.get_salary_with_bonus())
print(manager1.get_salary_with_bonus())
print(manager2.get_salary_with_bonus())
