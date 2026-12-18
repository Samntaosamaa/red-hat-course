class Worker:
    def __init__(self, name, salary, years_worked):
        self.name = name
        self.salary = salary
        self.years_worked = years_worked

    def name_method(self):
        return self.name

    def pension(self):
        return self.years_worked * 0.10 * self.salary


class Manager(Worker):
    def pension(self):
        return self.years_worked * 0.20 * self.salary


class Executive(Manager):
    def pension(self):
        return self.years_worked * 0.30 * self.salary


worker = Worker("Ahmed", 10000, 5)
manager = Manager("Ali", 15000, 5)
executive = Executive("Omar", 20000, 5)

print(worker.name_method(), worker.pension())
print(manager.name_method(), manager.pension())
print(executive.name_method(), executive.pension())