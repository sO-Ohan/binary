# THE SAME TRAVERSALS WITHOUT RECURSION -- you drive the stack yourself.
from bt import sample_tree

root = sample_tree()


def preorder_iter(root):
    if root is None:
        return []
    out, stack = [], [root]
    while stack:
        node = stack.pop()             # take the most recent node
        out.append(node.data)          # visit it immediately (Root first)
        # push RIGHT first so LEFT comes off the stack first
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return out


def inorder_iter(root):
    out, stack, cur = [], [], root
    while stack or cur:
        while cur:                     # dive as far LEFT as possible
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()              # deepest unvisited node
        out.append(cur.data)           # visit it (Root in the middle)
        cur = cur.right                # then handle its right subtree
    return out


def postorder_iter(root):
    # Trick: do a modified preorder (Root,Right,Left) then REVERSE it.
    if root is None:
        return []
    out, stack = [], [root]
    while stack:
        node = stack.pop()
        out.append(node.data)
        if node.left:
            stack.append(node.left)    # left pushed first
        if node.right:
            stack.append(node.right)   # right popped first
    return out[::-1]                   # reverse -> Left,Right,Root


print("preorder  :", preorder_iter(root))
print("inorder   :", inorder_iter(root))
print("postorder :", postorder_iter(root))
