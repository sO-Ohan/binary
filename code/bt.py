"""bt.py -- shared building blocks imported by every other example file."""


class Node:
    """A single node of a binary tree."""

    def __init__(self, data):
        self.data = data    # the value stored inside this node
        self.left = None    # reference to the left child (None means "no child")
        self.right = None   # reference to the right child


def sample_tree():
    """Builds this plain binary tree (NOT sorted) and returns its root:

            1
          /   \\
         2     3
        / \\   / \\
       4   5 6   7
    """
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)
    root.right.left = Node(6)
    root.right.right = Node(7)
    return root


def sample_bst():
    """Builds this Binary Search Tree and returns its root:

            50
          /    \\
        30      70
       /  \\    /  \\
      20   40 60    80
    """
    root = Node(50)
    root.left = Node(30)
    root.right = Node(70)
    root.left.left = Node(20)
    root.left.right = Node(40)
    root.right.left = Node(60)
    root.right.right = Node(80)
    return root


def show(node, indent=""):
    """Prints the tree sideways so you can SEE it. Right child on top."""
    if node is None:
        return
    show(node.right, indent + "     ")
    print(indent + str(node.data))
    show(node.left, indent + "     ")


def levels(root):
    """Utility: level-order grouped one list per level (see Section 3.4)."""
    from collections import deque
    if root is None:
        return []
    out, q = [], deque([root])
    while q:
        n = len(q)
        row = []
        for _ in range(n):
            node = q.popleft()
            row.append(node.data)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        out.append(row)
    return out
