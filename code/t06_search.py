# SEARCHING A PLAIN BINARY TREE.
# There is NO ordering rule, so you cannot pick a side -- you must look at
# EVERY node in the worst case. That is O(n). (A BST fixes exactly this.)
from collections import deque
from bt import sample_tree

root = sample_tree()


def contains(node, target):
    """True/False -- recursive depth-first search."""
    if node is None:
        return False
    if node.data == target:
        return True
    # search BOTH sides; `or` stops early if the left side already found it
    return contains(node.left, target) or contains(node.right, target)


def find_node(node, target):
    """Returns the NODE object itself (or None) -- useful for deletion later."""
    if node is None or node.data == target:
        return node
    found = find_node(node.left, target)
    if found is not None:
        return found
    return find_node(node.right, target)


def contains_bfs(root, target):
    """Same job with a queue -- finds shallow matches sooner."""
    if root is None:
        return False
    q = deque([root])
    while q:
        node = q.popleft()
        if node.data == target:
            return True
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
    return False


print("contains 6      :", contains(root, 6))
print("contains 99     :", contains(root, 99))
print("find_node(5)    :", find_node(root, 5).data)
print("find_node(99)   :", find_node(root, 99))
print("contains_bfs 7  :", contains_bfs(root, 7))
