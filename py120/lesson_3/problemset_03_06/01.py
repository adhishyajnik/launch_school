"""
Create a Person class with a "private" attribute _name. Use properties to
create a getter and setter for the _name attribute. The _name attribute must be
a string. Be sure to test your code.
"""


class Person:
    def __init__(self, name):
        self.name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if not name or not isinstance(name, str):
            raise TypeError("name must be a non-empty string")
        self._name = name


mike = Person("Mike")
print(mike.name)  # Mike

mike.name = "Michael"
print(mike.name)  # Michael

# mike.name = 57  # TypeError
# mike.name = ""  # TypeError
# joe = Person()  # TypeError (missing 1 positional argument)
joe = Person("")  # TypeError
