# BUILDING A BALANCED BST, AND WHY INSERT ORDER DECIDES EVERYTHING.
from bt import Node, levels, show


def insert(node, value):
    if node is None:
        return Node(value)
    if value < node.data:
        node.left = insert(node.left, value)
    elif value > node.data:
        node.right = insert(node.right, value)
    return node


def height(node):
    return 0 if node is None else 1 + max(height(node.left), height(node.right))


def inorder(n):
    return [] if n is None else inorder(n.left) + [n.data] + inorder(n.right)


def sorted_array_to_bst(arr):
    """Take the MIDDLE element as the root -> both halves get equal sizes ->
    the tree is as short as possible."""
    if not arr:
        return None
    mid = len(arr) // 2
    node = Node(arr[mid])
    node.left = sorted_array_to_bst(arr[:mid])     # everything before the middle
    node.right = sorted_array_to_bst(arr[mid + 1:])  # everything after
    return node


def rebalance(root):
    """BST -> sorted list (inorder) -> balanced BST. A 2-step classic."""
    return sorted_array_to_bst(inorder(root))


data = [10, 20, 30, 40, 50, 60, 70]

# WORST CASE: inserting already-sorted data makes a right-skewed chain.
skewed = None
for v in data:
    skewed = insert(skewed, v)
print("insert sorted -> levels :", levels(skewed))
print("               height    :", height(skewed), "(= n, degenerate: acts like a linked list)")

# BEST CASE: build from the middle out.
balanced = sorted_array_to_bst(data)
print("middle-out    -> levels :", levels(balanced))
print("               height    :", height(balanced), "(= ceil(log2(n+1)), minimum possible)")

print("both hold the same values:", inorder(skewed) == inorder(balanced) == data)

fixed = rebalance(skewed)
print("rebalanced skewed tree  :", levels(fixed), "height:", height(fixed))

print("--- balanced tree, sideways ---")
show(balanced)
print("--- skewed tree, sideways ---")
show(skewed)
