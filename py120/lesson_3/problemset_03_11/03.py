"""
Modify your answer to the previous problem so it handles both ZeroDivisionError
and ValueError with a single exception handler. The output for both exception
types can be obtained from the exception object.
"""


def a_div_b():
    num = input("Enter the numerator: ")
    den = input("Enter the denominator: ")
    try:
        result = float(num) / float(den)
    except (ValueError, ZeroDivisionError) as e:
        print(f"Error: {e}")
    else:
        print(result)
    finally:
        print("End of the program")


a_div_b()
