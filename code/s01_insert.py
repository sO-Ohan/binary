# BST INSERT.  THE BST RULE (must hold at EVERY node):
#     everything in the LEFT subtree  <  node.data  <  everything in the RIGHT subtree
# So at each step you compare once and throw away half the tree.
from bt import Node, levels, show


def insert(node, value):
    """Recursive. Returns the subtree root, so the caller must re-assign it."""
    if node is None:
        return Node(value)               # found the empty spot -> plant the node
    if value < node.data:
        node.left = insert(node.left, value)    # re-attach the returned subtree
    elif value > node.data:
        node.right = insert(node.right, value)
    # value == node.data -> duplicate: this version simply ignores it
    return node


def insert_iterative(root, value):
    """Same result, using a loop and a `parent` pointer."""
    new_node = Node(value)
    if root is None:
        return new_node
    parent, cur = None, root
    while cur is not None:               # walk down until you fall off the tree
        parent = cur
        if value < cur.data:
            cur = cur.left
        elif value > cur.data:
            cur = cur.right
        else:
            return root                  # duplicate -> ignore
    if value < parent.data:              # hang the new node off the last parent
        parent.left = new_node
    else:
        parent.right = new_node
    return root


root = None
for v in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, v)               # NOTE the re-assignment on every call
print("after inserts   :", levels(root))

root = insert(root, 35)                  # 35 < 50 -> left, > 30 -> right, < 40 -> left
print("after adding 35 :", levels(root))
root = insert(root, 50)                  # duplicate -> ignored
print("after adding 50 :", levels(root))

root2 = None
for v in [50, 30, 70, 20, 40, 60, 80]:
    root2 = insert_iterative(root2, v)
print("iterative build :", levels(root2))

print("--- shape (sideways, right on top) ---")
show(root2)
