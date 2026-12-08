"""
Without running the code below, what would each snippet do were you to run it?
"""


class Greeting:
    def greet(self, message):
        print(message)


class Hello(Greeting):
    def hi(self):
        self.greet("Hello")


class Goodbye(Greeting):
    def bye(self):
        self.greet("Goodbye")


# Snippet 1
hello = Hello()
hello.hi()
# Hello


# Snippet 2
# hello = Hello()
# hello.bye()
# AttributeError: 'Hello' object has no attribute 'bye'


# Snippet 3
# hello = Hello()
# hello.greet()
# TypeError: missing 1 required positional argument 'message'


# Snippet 4
hello = Hello()
hello.greet("Goodbye")
# Goodbye


# Snippet 5
Hello.hi()
# TypeError: missing 1 required positional argument 'self'
