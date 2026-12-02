"""
Create a Cat class that has a single method named get_name that returns the
name instance variable. Without initializing name, try to instantiate a Cat
object and call get_name. Print Name not set! when the error occurs.
"""


class Cat:
    def get_name(self):
        if not hasattr(self, "name"):
            self.name = "Name not set!"
        return self.name


class Dog:
    def get_name(self):
        try:
            return self.name
        except AttributeError:
            return "Name not set!"


fluffy = Cat()
print(fluffy.get_name())

fido = Dog()
print(fido.get_name())
