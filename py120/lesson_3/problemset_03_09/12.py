"""
Consider the code below. Without running the code, what will this code output,
and why?
"""


class Cat:
    sound = "meow"

    @classmethod
    def make_sound(cls):
        return cls.sound


class Lion(Cat):
    sound = "roar"


print(Lion.make_sound())
# roar
