# SHAPE QUESTIONS: mirror, identical, balanced, symmetric, diameter.
from bt import Node, sample_tree, levels

root = sample_tree()


def mirror(node):
    """Flips the tree IN PLACE: every left/right pair is swapped."""
    if node is None:
        return None
    node.left, node.right = node.right, node.left   # swap this level
    mirror(node.left)                                # then fix both subtrees
    mirror(node.right)
    return node


def identical(a, b):
    """Same shape AND same values?"""
    if a is None and b is None:
        return True                      # both empty -> match
    if a is None or b is None:
        return False                     # only one empty -> mismatch
    return (a.data == b.data
            and identical(a.left, b.left)
            and identical(a.right, b.right))


def is_symmetric(node):
    """Is the tree its own mirror image?"""
    def same_mirror(a, b):
        if a is None and b is None:
            return True
        if a is None or b is None:
            return False
        return (a.data == b.data
                and same_mirror(a.left, b.right)    # note the CROSS comparison
                and same_mirror(a.right, b.left))
    return node is None or same_mirror(node.left, node.right)


def height(node):
    return 0 if node is None else 1 + max(height(node.left), height(node.right))


def is_balanced(node):
    """Height-balanced = at EVERY node, |height(L) - height(R)| <= 1."""
    if node is None:
        return True
    if abs(height(node.left) - height(node.right)) > 1:
        return False
    return is_balanced(node.left) and is_balanced(node.right)


def diameter(node):
    """Longest path (in nodes) between any two nodes. It either passes through
    this node, or lies entirely inside one of the subtrees."""
    if node is None:
        return 0
    through_me = height(node.left) + height(node.right) + 1
    return max(through_me, diameter(node.left), diameter(node.right))


copy = sample_tree()
print("identical to a fresh copy :", identical(root, copy))
print("height                    :", height(root))
print("balanced                  :", is_balanced(root))
print("symmetric                 :", is_symmetric(root))
print("diameter (nodes)          :", diameter(root))

print("before mirror :", levels(root))
mirror(root)
print("after  mirror :", levels(root))
print("identical now :", identical(root, copy))

# A skewed tree: every node has only a left child -> worst possible shape.
skew = Node(1)
skew.left = Node(2)
skew.left.left = Node(3)
skew.left.left.left = Node(4)
print("skewed levels :", levels(skew))
print("skewed height :", height(skew), "| balanced:", is_balanced(skew))
