"""
Modify your answer from the previous problem to raise a custom exception named
NegativeNumberError instead of an ordinary ValueError exception.
"""


class NegativeNumberError(ValueError):
    def __init__(self, message="Number must not be negative."):
        super().__init__(message)


def is_pos_num():
    number = float(input("Please enter a non-negative number: "))
    if number < 0:
        raise NegativeNumberError
    print(f"You entered {number}")


is_pos_num()
