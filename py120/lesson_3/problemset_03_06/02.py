"""
Update your answer from problem 1 to disallow empty strings. You should raise a
ValueError. Be sure to test your code.
"""


class Person:
    def __init__(self, name):
        self.name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if not name:
            raise ValueError("name must be a non-empty string")
        if not isinstance(name, str):
            raise TypeError("name must be a string")
        self._name = name


mike = Person("Mike")
print(mike.name)  # Mike

mike.name = "Michael"
print(mike.name)  # Michael

# mike.name = 57  # TypeError
# mike.name = ""  # ValueError
# joe = Person()  # TypeError (missing 1 positional argument)
joe = Person("")  # ValueError
