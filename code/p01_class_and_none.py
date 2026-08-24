# PREREQUISITE 1: a class is a blueprint; an object is one thing built from it.

class Box:
    def __init__(self, data):   # __init__ runs automatically when you write Box(...)
        self.data = data        # `self` = "this particular object"
        self.next = None        # None = "points at nothing yet" (empty pointer)


b = Box(10)          # build one object
print(b.data)        # read a field with dot notation
print(b.next)        # still empty

b.next = Box(20)     # store ANOTHER object inside this one -> that is how trees are linked
print(b.next.data)   # chain the dots to walk one step

# `is None` is the safe way to test "is this pointer empty?"
print(b.next is None)
print(Box(5).next is None)
