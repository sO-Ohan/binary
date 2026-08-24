# COUNTING THINGS. Every one of these is the same shape:
#   base case for None, then combine the answer of left and right.
from bt import sample_tree

root = sample_tree()


def height_edges(node):
    """Height counted in EDGES. Empty tree = -1, single node = 0."""
    if node is None:
        return -1
    return 1 + max(height_edges(node.left), height_edges(node.right))


def height_nodes(node):
    """Height counted in NODES (= number of levels). Empty = 0, single = 1."""
    if node is None:
        return 0
    return 1 + max(height_nodes(node.left), height_nodes(node.right))


def size(node):
    """Total number of nodes."""
    if node is None:
        return 0
    return 1 + size(node.left) + size(node.right)


def count_leaves(node):
    """A LEAF has no children at all."""
    if node is None:
        return 0
    if node.left is None and node.right is None:
        return 1
    return count_leaves(node.left) + count_leaves(node.right)


def count_internal(node):
    """INTERNAL (non-leaf) node = has at least one child."""
    if node is None or (node.left is None and node.right is None):
        return 0
    return 1 + count_internal(node.left) + count_internal(node.right)


def total_sum(node):
    if node is None:
        return 0                       # 0 is the neutral value for adding
    return node.data + total_sum(node.left) + total_sum(node.right)


def find_max(node):
    if node is None:
        return float('-inf')           # "smaller than everything" neutral value
    return max(node.data, find_max(node.left), find_max(node.right))


def depth_of(node, target, d=0):
    """Depth = number of edges from the ROOT down to `target`. -1 if absent."""
    if node is None:
        return -1
    if node.data == target:
        return d
    left = depth_of(node.left, target, d + 1)
    if left != -1:                     # found on the left, stop searching
        return left
    return depth_of(node.right, target, d + 1)


print("height (edges)  :", height_edges(root))
print("height (nodes)  :", height_nodes(root))
print("size            :", size(root))
print("leaves          :", count_leaves(root))
print("internal nodes  :", count_internal(root))
print("sum of all data :", total_sum(root))
print("maximum value   :", find_max(root))
print("depth of 5      :", depth_of(root, 5))
print("depth of 99     :", depth_of(root, 99))
