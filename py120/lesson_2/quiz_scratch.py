class Student:
    def __init__(self, name, grade=None):
        self.name = name
        self.grade = grade

    def __repr__(self):
        return f"{self.__class__.__name__} {self.name}"


ade = Student("Adewale")
print(ade)  # Student Adewale
