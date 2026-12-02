"""
Consider the code below. Without running the code, when an instance of Pine is
created, what value will its type attribute have? Why?
"""


class Tree:
    def __init__(self):
        self.type = "Generic Tree"


class Pine(Tree):
    def __init__(self):
        super().__init__()
        self.type = "Pine Tree"


pine = Pine()
print(pine.type)  # Pine Tree
# The Pine class's __init__ method first calls its superclass's __init__ method,
# which sets self.type to Generic Tree, and next reassigns self.type to
# Pine Tree. Python's MRO looks for self.type in the calling object's class
# (Pine) and returns the value of self.type found there, never checking its
# superclass (Tree).
