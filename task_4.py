class EmployeeSalary:
    hourly_payment = 400
    def __init__(self, name, rest_days, hours=None, email=None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email
        

    @classmethod
    def get_hours(cls, name, rest_days, hours=None, email=None):
        hours = (7-rest_days)*8
        return cls(name, rest_days, hours, email)
    
    @classmethod
    def get_email(cls, name, rest_days, hours=None, email=None):
        email = f"{name}@email.com"
        return cls(name, rest_days, hours, email)
    
    @classmethod
    def set_hourly_payment(cls,new_payment):
        cls.hourly_payment = new_payment
    
    def salary(self):
        return self.hours*self.hourly_payment
    
employee = EmployeeSalary.get_email('Maga', 3, 30)
employee = EmployeeSalary.get_hours( "Maga", 3)
EmployeeSalary.set_hourly_payment(300)
print(employee.hours)
print(employee.email)
print(employee.salary())
