# LCA AND RANGE QUERIES IN A BST -- much simpler than in a plain binary tree,
# because the ordering tells you which way to go.
from bt import sample_bst

root = sample_bst()          # 50 / 30,70 / 20,40,60,80


def lca_bst(node, a, b):
    """If both values are smaller than this node, the answer is on the left;
    if both are bigger, it is on the right; otherwise they SPLIT here -> answer."""
    while node is not None:
        if a < node.data and b < node.data:
            node = node.left
        elif a > node.data and b > node.data:
            node = node.right
        else:
            return node.data              # the split point (or one of a/b itself)
    return None


def range_query(node, low, high, out=None):
    """All values in [low, high], in sorted order, PRUNING useless subtrees."""
    if out is None:
        out = []
    if node is None:
        return out
    if node.data > low:                   # anything smaller can only be on the left
        range_query(node.left, low, high, out)
    if low <= node.data <= high:
        out.append(node.data)
    if node.data < high:                  # anything larger can only be on the right
        range_query(node.right, low, high, out)
    return out


def count_in_range(node, low, high):
    return len(range_query(node, low, high))


print("LCA(20, 40)     :", lca_bst(root, 20, 40))
print("LCA(20, 60)     :", lca_bst(root, 20, 60))
print("LCA(60, 80)     :", lca_bst(root, 60, 80))
print("LCA(30, 40)     :", lca_bst(root, 30, 40), "<- an ancestor may BE one of them")
print("range [25, 65]  :", range_query(root, 25, 65))
print("range [10, 100] :", range_query(root, 10, 100))
print("count [35, 75]  :", count_in_range(root, 35, 75))
