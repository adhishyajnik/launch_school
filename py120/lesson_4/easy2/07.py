"""
What would happen if you ran the following code? Don't run it until you've
checked your answer:
"""


class Television:
    @classmethod
    def manufacturer(cls):
        return "Amazon"

    def model(self):
        return "Omni Fire"


tv = Television()
print(tv.manufacturer())  # Amazon
print(tv.model())  # Omni Fire

print(Television.manufacturer())  # Amazon
print(Television.model())
# TypeError: missing 1 required positional argument: 'self'
