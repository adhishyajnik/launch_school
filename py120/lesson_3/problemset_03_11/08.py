"""
Given the global dictionary below, write a Python function get_age(name) that
takes a student's name as an argument and returns their age. If the student's
name isn't in the dictionary, the function should return 'Student not found'.
"""

students = {"John": 25, "Jane": 22, "Doe": 30}


def get_age(name):
    try:
        return students[name]
    except KeyError:
        return "Student not found."
    except Exception as e:
        return f"{type(e).__name__}: {e}"


print(get_age("John"))  # 25
print(get_age("Jane"))  # 22
print(get_age("Doe"))  # 30
print(get_age("Dave"))  # Student not found.
print(get_age("Carlos"))  # Student not found.
print(get_age(50))  # Student not found.
print(get_age(["John"]))  # TypeError unhashable type
