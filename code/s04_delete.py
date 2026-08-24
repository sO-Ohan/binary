# BST DELETE -- the most exam-heavy topic. THREE cases:
#   CASE 1  leaf (no children)      -> just remove it (return None)
#   CASE 2  exactly one child       -> replace the node with that child
#   CASE 3  two children            -> copy the INORDER SUCCESSOR's value into
#                                      this node, then delete the successor
#                                      from the RIGHT subtree.
# Inorder successor = smallest value in the right subtree = leftmost node there.
# (The inorder PREDECESSOR -- largest in the left subtree -- works equally well.)
from bt import Node, levels


def insert(node, value):
    if node is None:
        return Node(value)
    if value < node.data:
        node.left = insert(node.left, value)
    elif value > node.data:
        node.right = insert(node.right, value)
    return node


def min_node(node):
    """Leftmost node of this subtree = its smallest value."""
    while node.left is not None:
        node = node.left
    return node


def delete(node, value):
    """Returns the new root of this subtree -- ALWAYS re-assign the result."""
    if node is None:
        return None                       # value not in the tree

    if value < node.data:                 # search phase
        node.left = delete(node.left, value)
    elif value > node.data:
        node.right = delete(node.right, value)
    else:
        # found the node to delete
        if node.left is None and node.right is None:
            return None                   # CASE 1: leaf -> parent gets None
        if node.left is None:
            return node.right             # CASE 2: only a right child
        if node.right is None:
            return node.left              # CASE 2: only a left child
        # CASE 3: two children
        succ = min_node(node.right)       # smallest value on the right side
        node.data = succ.data             # copy the value up
        node.right = delete(node.right, succ.data)   # remove the duplicate below
    return node


def inorder(n):
    return [] if n is None else inorder(n.left) + [n.data] + inorder(n.right)


root = None
for v in [50, 30, 70, 20, 40, 60, 80, 35, 65]:
    root = insert(root, v)
print("start    levels :", levels(root))
print("start    inorder:", inorder(root))

root = delete(root, 20)      # CASE 1: 20 is a leaf
print("del 20 (leaf)   :", levels(root))

root = delete(root, 40)      # CASE 2: 40 has only a left child (35)
print("del 40 (1 child):", levels(root))

root = delete(root, 70)      # CASE 3: 70 has 60 and 80 -> successor is 65
print("del 70 (2 child):", levels(root))

root = delete(root, 50)      # CASE 3 on the ROOT -> successor is 60
print("del 50 (root)   :", levels(root))

root = delete(root, 999)     # absent -> tree unchanged
print("del 999 (absent):", levels(root))
print("final    inorder:", inorder(root), "<- still sorted, so the BST is intact")
