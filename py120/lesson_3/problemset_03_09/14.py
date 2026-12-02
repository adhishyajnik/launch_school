"""
Consider the code below. Without running this code, what will happen if you
were to run it? Why?
"""


class A:
    def __init__(self):
        self.var_a = "A class variable"


class B(A):
    def __init__(self):
        self.var_b = "B class variable"


b = B()
print(b.var_a)
# This will raise an AttributeError because b has no var_a attribute.
# Class B's __init__ method doesn't call its superclass's __init__ method,
# so var_a is never initialized in class B objects. Classes don't inherit
# instance variables; they only inherit behaviors.
