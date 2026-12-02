"""
Write a program that asks the user for a number. If the input isn't a number,
let Python raise an appropriate exception. If the number is negative, raise a
ValueError with an appropriate error message. If the number isn't negative,
print a message that shows its value.
"""


def is_pos_num():
    number = float(input("Please enter a non-negative number: "))
    if number < 0:
        raise ValueError("Number must not be negative.")
    print(f"You entered {number}")


is_pos_num()
