"""
Add a get_breed method to the Dog class from your answer to the previous
problem. The method should return the dog's breed. Use the method to print the
breeds of the two dog objects you created in the previous problem. You should
also mark the breed instance variable for internal use only.
"""


class Dog:
    def __init__(self, breed):
        self._breed = breed

    def get_breed(self):
        return self._breed


golden = Dog("Golden Retriever")
poodle = Dog("Poodle")

print(golden.get_breed())
print(poodle.get_breed())
