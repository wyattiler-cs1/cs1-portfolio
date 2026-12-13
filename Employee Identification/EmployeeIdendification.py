#EmployeeIdendification.py

"""This program will store employee's name, identification and birth date.
It will also track how many sick and vacation days they have left."""


class Employee:
    """Employee class will store name, id, birthdate, sick and vacation day."""
    
    def __init__(self, name, identification, month, day, year, sickdays, vacationdays):
        
        self.name = (name)
        self.identification = int(identification)
        self.month = int(month)
        self.day = int(day)
        self.year = int(year)
        self.sickdays = int(sickdays)
        self.vacationdays = int(vacationdays)
        
        if sickdays <0:
            raise ValueError("Sick days must be positive.")
        if vacationdays <0:
            raise ValueError("Vacation days must be positive.")
            
        if month < 1 or month > 12:
            raise ValueError("Month must be entered 1-12")
        if day <1 or day > 31:
            raise ValueError("Day must be entered 1-31")
        if year < 1900:
            raise ValueError("Must enter a valid year.")
        
    def usesickday(self):
        if self.sickdays == 0:
            print("No more sick days left.")
        else:
            self.sickdays -= 1

    def usevacationday(self):
        if self.vacationdays == 0:
            print("No more vacation days left.")
        else:
            self.vacationdays -= 1

        
    def __repr__(self):
        return(f"{self.name}, {self.identification}, {self.month}/{self.day}/{self.year}, {self.sickdays} sick days, {self.vacationdays} vacation days")

employee1 = Employee("John Smith", 90743, 4, 9, 1991, 8, 9)
employee2 = Employee("Sarah Scott", 67891, 9, 4, 1990, 3, 5)
employee3 = Employee("Jill Summers", 23456, 1, 19, 1982, 4, 18)



print(employee1)
print()
print(employee2)
print()
print(employee3)
print()

employee1.usesickday()
print(employee1)

print()

employee3.usevacationday()
print(employee3)