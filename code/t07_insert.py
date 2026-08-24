# INSERTING INTO A PLAIN BINARY TREE.
# No ordering rule exists, so the standard rule is: put the new node in the
# FIRST empty slot found in level order. That keeps the tree COMPLETE.
from collections import deque
from bt import Node, sample_tree, levels

root = sample_tree()


def insert_level_order(root, value):
    """Returns the (possibly new) root."""
    new_node = Node(value)
    if root is None:
        return new_node                # empty tree -> the new node IS the root
    q = deque([root])
    while q:
        node = q.popleft()
        if node.left is None:          # first free left slot wins
            node.left = new_node
            return root
        q.append(node.left)
        if node.right is None:         # otherwise first free right slot
            node.right = new_node
            return root
        q.append(node.right)


print("before:", levels(root))
root = insert_level_order(root, 8)     # goes under 4 (left)
print("add 8 :", levels(root))
root = insert_level_order(root, 9)     # goes under 4 (right)
print("add 9 :", levels(root))
root = insert_level_order(root, 10)    # goes under 5 (left)
print("add 10:", levels(root))
