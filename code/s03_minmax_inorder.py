# THE SINGLE MOST USEFUL BST FACT:
#     INORDER traversal of a BST prints the values in SORTED ORDER.
from bt import sample_bst

root = sample_bst()


def inorder_list(node):
    if node is None:
        return []
    return inorder_list(node.left) + [node.data] + inorder_list(node.right)


def find_min(node):
    """Smallest value = keep going LEFT until you cannot."""
    if node is None:
        return None
    while node.left is not None:
        node = node.left
    return node.data


def find_max(node):
    """Largest value = keep going RIGHT until you cannot."""
    if node is None:
        return None
    while node.right is not None:
        node = node.right
    return node.data


def height(node):
    return 0 if node is None else 1 + max(height(node.left), height(node.right))


print("inorder (sorted!) :", inorder_list(root))
print("min               :", find_min(root))
print("max               :", find_max(root))
print("height (nodes)    :", height(root))

# Preorder and postorder of a BST are NOT sorted -- only inorder is.
def preorder_list(n):
    return [] if n is None else [n.data] + preorder_list(n.left) + preorder_list(n.right)


def postorder_list(n):
    return [] if n is None else postorder_list(n.left) + postorder_list(n.right) + [n.data]


print("preorder          :", preorder_list(root))
print("postorder         :", postorder_list(root))
print("is inorder sorted :", inorder_list(root) == sorted(inorder_list(root)))
