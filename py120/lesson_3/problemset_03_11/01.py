"""
Write a program that asks the user for two numbers and divides the first number
by the second number. Handle any potential ZeroDivisionError or ValueError
exceptions (there is no need to retry inputs in this problem).
"""


def a_div_b():
    num = input("Enter the numerator: ")
    den = input("Enter the denominator: ")
    try:
        print(float(num) / float(den))
    except ValueError:
        print("Numerator and denominator must be numbers.")
    except ZeroDivisionError:
        print("Denominator must not be zero.")


a_div_b()
