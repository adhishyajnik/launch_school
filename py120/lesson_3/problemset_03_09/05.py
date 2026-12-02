"""
Define a Student class that has a class variable named school_name. You should
initialize the school name to 'Oxford'. After defining the class, instantiate
an instance of the Student class and print the school name using that instance.
"""


class Student:
    school_name = "Oxford"

    def __init__(self):
        pass


dave = Student()
print(dave.__class__.school_name)
print(dave.school_name)
