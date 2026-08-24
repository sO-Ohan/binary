# IS THIS TREE A VALID BST?  Classic trap question.
from bt import Node, sample_bst


def is_bst_WRONG(node):
    """BUGGY -- it only checks each node against its DIRECT children."""
    if node is None:
        return True
    if node.left and node.left.data > node.data:
        return False
    if node.right and node.right.data < node.data:
        return False
    return is_bst_WRONG(node.left) and is_bst_WRONG(node.right)


def is_bst(node, low=float('-inf'), high=float('inf')):
    """CORRECT -- carry an allowed RANGE down the tree.
    Going left tightens the upper bound, going right tightens the lower bound."""
    if node is None:
        return True                       # an empty subtree is a valid BST
    if not (low < node.data < high):
        return False
    return (is_bst(node.left, low, node.data)      # left must stay below node
            and is_bst(node.right, node.data, high))  # right must stay above node


def is_bst_inorder(node):
    """Alternative: a tree is a BST exactly when its inorder is strictly sorted."""
    vals = []

    def walk(n):
        if n is None:
            return
        walk(n.left)
        vals.append(n.data)
        walk(n.right)

    walk(node)
    return all(vals[i] < vals[i + 1] for i in range(len(vals) - 1))


good = sample_bst()

# THE COUNTER-EXAMPLE. Every parent/child pair below is locally legal
# (60 > 30, so it is a fine right child of 30), yet 60 sits in the LEFT
# subtree of 50 while 60 > 50 -- so the tree is NOT a BST.
bad = Node(50)
bad.left = Node(30)
bad.right = Node(70)
bad.left.left = Node(20)
bad.left.right = Node(60)     # 60 > 30 (ok locally) but 60 > 50 on the LEFT side!

print("good tree -> is_bst_WRONG :", is_bst_WRONG(good))
print("good tree -> is_bst       :", is_bst(good))
print("good tree -> inorder check:", is_bst_inorder(good))
print("bad  tree -> is_bst_WRONG :", is_bst_WRONG(bad), "  <-- WRONG ANSWER")
print("bad  tree -> is_bst       :", is_bst(bad))
print("bad  tree -> inorder check:", is_bst_inorder(bad))


def inorder(n):
    return [] if n is None else inorder(n.left) + [n.data] + inorder(n.right)


print("bad tree inorder          :", inorder(bad), "<- 60 out of place")
