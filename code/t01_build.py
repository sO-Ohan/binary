# Building a binary tree BY HAND, one link at a time.
from bt import Node, show

root = Node(1)                 # level 0 : the root
root.left = Node(2)            # level 1 : 2 hangs to the LEFT of 1
root.right = Node(3)           # level 1 : 3 hangs to the RIGHT of 1
root.left.left = Node(4)       # level 2 : reached by root -> left -> left
root.left.right = Node(5)
root.right.left = Node(6)
root.right.right = Node(7)

# Reading values back out: follow the same dots.
print("root          =", root.data)
print("root.left     =", root.left.data)
print("root.right    =", root.right.data)
print("root.left.left=", root.left.left.data)
print("4's children  =", root.left.left.left, root.left.left.right)  # both None -> it is a LEAF

print("--- tree drawn sideways (rotate your head 90 deg left) ---")
show(root)
