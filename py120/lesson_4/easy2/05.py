"""
Modify the code from the previous question so that calling Hello.hi() on the
class (rather than an instance) still uses Greeting's instance method greet()
to print "Hi".
"""


class Greeting:
    def greet(self, message):
        print(message)


class Hello(Greeting):
    def hi(self):
        self.greet("Hello")

    @classmethod
    def hi(cls):
        Greeting().greet("Hi")


class Goodbye(Greeting):
    def bye(self):
        self.__class__.greet("Goodbye")


Hello.hi()
# Hi

# Snippet 1
hello = Hello()
hello.hi()
# Hi
