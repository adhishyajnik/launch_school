"""
Create a Rectangle class with attributes _width and _height. Add properties to
get the width and height but to disallow modification after the object is
created (i.e., no setters).
"""


class Rectangle:
    def __init__(self, width, height):
        self._width = width
        self._height = height

    @property
    def width(self):
        return self._width

    @property
    def height(self):
        return self._height


rect = Rectangle(5, 10)

print(rect.width)  # 5
print(rect.height)  # 10

# rect.width = 20  # AttributeError
rect.height = 15  # AttributeError
