# PREREQUISITE 2: objects are handled by REFERENCE, not copied.

class Box:
    def __init__(self, data):
        self.data = data


a = Box(1)
b = a               # b is NOT a copy -- both names point to the SAME object
b.data = 99
print(a.data)       # changing through b changed what a sees
print(a is b)       # `is` asks: same object in memory?

# But re-ASSIGNING a name only moves that one name:
b = Box(7)
print(a.data, b.data)
print(a is b)

# Why this matters for trees:
# `node.left = Node(4)` glues a real object under the tree.
# `node = Node(4)` inside a function only moves the local name -> the tree is unchanged.


def broken(node):
    node = Box(1000)    # rebinds the LOCAL name only


def works(node):
    node.data = 1000    # reaches into the shared object -> caller sees it


t = Box(5)
broken(t)
print(t.data)
works(t)
print(t.data)
