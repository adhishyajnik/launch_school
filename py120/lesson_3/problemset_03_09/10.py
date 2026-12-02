"""
Consider the code below. Without running the above code, what will it output?
If it raises an error, explain why and how to fix it.
"""


class Bird:
    def __init__(self, species):
        self.species = species


class Sparrow(Bird):
    def __init__(self, species, color):
        self.color = color


birdie = Sparrow("sparrow", "brown")
print(birdie.species)  # What will this output?
# This will raise an AttributeError because Sparrow has no attribute species,
# it is never initialized by calling Bird's __init__ method

# We can fix this by adding super().__init__(species) to Sparrow's __init__
