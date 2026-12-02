"""
Consider the class below.

Create the methods needed so you can compare Cat objects for equality and
inequality by their name value. The comparisons should ignore case and should
work for the == and != operators. If the right-hand operand is not a Cat
object, the methods should return NotImplemented.

Be sure to write test cases to demonstrate that your methods work as intended.
"""


class Cat:
    def __init__(self, name):
        self.name = name

    def __eq__(self, other):
        if not isinstance(other, Cat):
            return NotImplemented
        return self.name.casefold() == other.name.casefold()

    def __ne__(self, other):
        if not isinstance(other, Cat):
            return NotImplemented
        return self.name.casefold() != other.name.casefold()


# Tests
leo = Cat("Leo")
felix = Cat("Felix")
leo2 = Cat("Leo")
leocaps = Cat("LEO")

print(leo == felix)  # False
print(leo == 5)  # False (identity comparison)
print(leo != felix)  # True
print(leo != 5)  # True (identity comparison)
print(leo == leo2)  # True
print(leo2 == leo)  # True
print(leo != leo2)  # False
print(leo2 != leo)  # False

print(leocaps == leo)  # True
print(leocaps == leo2)  # True
print(leocaps != leo)  # False
print(leocaps != leo2)  # False
