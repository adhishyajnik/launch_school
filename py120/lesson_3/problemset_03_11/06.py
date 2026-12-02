"""
Write a function that takes a list of numbers and returns the inverse of each
number (if n is a number, then 1 / n is its inverse). Handle any exceptions
that might occur.
"""


def invert_nums(num_list):
    result = []
    for num in num_list:
        try:
            result.append(1 / num)
        except ZeroDivisionError:
            result.append(float("inf"))
        except TypeError as e:
            print(f"{e.__class__.__name__}: {e}")
    print(result)


invert_nums([1, 2, 3, 4, 5])  # no error

invert_nums([4, 3, 2, 1, 0])  # last elem is inf

invert_nums((1, 2, 3, 4, 5))  # no error

invert_nums({1, 2, 3, 4, 5})  # nums may be out of order

invert_nums("12345")  # 5 TypeErrors and []

invert_nums([1.0, 2.0, 3.0, 4.0, 5.0])  # no error

invert_nums(
    {1: "first", 2: "second", 3: "third"}
)  # no error b/c keys are nums

invert_nums({"first": 1, "second": 2, "third": 3})  # 3 TypeErrors and []

invert_nums([1, 2, 3, "k", 0])  # TypeError, 4-elem list, last elem is inf

invert_nums([1, 2, 3, 0, "k"])  # TypeError 4-elem list, last elem is inf
