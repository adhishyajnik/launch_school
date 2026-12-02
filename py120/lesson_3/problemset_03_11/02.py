"""
Expand your answer to the previous program so it prints the result only when no
exceptions are raised. You should also print End of the program regardless of
whether an exception is raised.
"""


def a_div_b():
    num = input("Enter the numerator: ")
    den = input("Enter the denominator: ")
    try:
        result = float(num) / float(den)
    except ValueError:
        print("Numerator and denominator must be numbers.")
    except ZeroDivisionError:
        print("Denominator must not be zero.")
    else:
        print(result)
    finally:
        print("End of the program")


a_div_b()
