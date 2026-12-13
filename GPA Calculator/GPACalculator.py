#GPACalculator.py

"""This program will calculate gpa once given the grades and amount of credits
 and classes of a student."""
 
class Course:
    """Class Course contains course name, number of credits, and grade."""
    
    def __init__(self, name, grade, credit):
        
        self.name = name
        self.credit = credit
        self.grade = grade
        
        if grade != "A":
            if grade != "B":
                if grade != "C":
                        if grade != "D":
                                if grade != "F":
                                    raise ValueError("Grade must be A, B, C, D, or F")

    def __repr__(self):
        self.name = self.name.upper()
        self.grade = self.grade.upper()
        return(f"{self.name}, {self.grade}, {self.credit} credits")
    
    def getPoints(self):
        if self.grade == "A":
            coursepoints = 4 * self.credit
        if self.grade == "B":
            coursepoints = 3 * self.credit
        if self.grade == "C":
            coursepoints = 2 * self.credit
        if self.grade == "D":
            coursepoints = self.credit
        if self.grade == "F":
            coursepoints = 0
            
        return coursepoints
    
def calculateGPA(courselist):
    totalpoints = 0
    totalcredits = 0
    for course in courselist:
        totalpoints += course.getPoints()
        totalcredits += course.credit
    GPA = totalpoints/totalcredits
    return(GPA)
    
totalpoints = 0
totalcredits = 0
courselist = []


numcourses = int(input("How many courses did you take?"))

for i in range(1, numcourses + 1):
    course = Course(input(f"What is the name of course {i}?"), input("What grade did you get?").upper(), int(input(f"How many credits is course {i}?")))
    courselist += [course]
    print(course)

coursegrade = []
for course in courselist:
    coursegrade += [course.grade]
print("\n Your grades in order are:")
for i in coursegrade:
    print(i)


print(f"Your GPA is: {calculateGPA(courselist): .3f}")    
    
    
    
    