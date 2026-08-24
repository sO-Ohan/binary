# TWO EXTRAS THAT SHOW UP OFTEN.
from bt import Node, levels


def insert(node, value):
    if node is None:
        return Node(value)
    if value < node.data:
        node.left = insert(node.left, value)
    elif value > node.data:
        node.right = insert(node.right, value)
    return node


# (A) REBUILD A BST FROM ITS PREORDER LIST.
# Preorder gives Root first; every value smaller than the root belongs left,
# every larger value belongs right -- and the split point is the FIRST value
# larger than the root.
def bst_from_preorder(pre):
    if not pre:
        return None
    root = Node(pre[0])
    i = 1
    while i < len(pre) and pre[i] < pre[0]:   # find where the right subtree starts
        i += 1
    root.left = bst_from_preorder(pre[1:i])
    root.right = bst_from_preorder(pre[i:])
    return root


def preorder(n):
    return [] if n is None else [n.data] + preorder(n.left) + preorder(n.right)


def inorder(n):
    return [] if n is None else inorder(n.left) + [n.data] + inorder(n.right)


pre = [50, 30, 20, 40, 70, 60, 80]
rebuilt = bst_from_preorder(pre)
print("preorder in      :", pre)
print("rebuilt levels   :", levels(rebuilt))
print("preorder matches :", preorder(rebuilt) == pre)
print("inorder (sorted) :", inorder(rebuilt))
# NOTE: for a BST, preorder ALONE is enough to rebuild the tree (inorder is just
# the sorted version of it). For a PLAIN binary tree you need TWO traversals,
# e.g. preorder + inorder.


# (B) WHY SHAPE MATTERS: count the comparisons a search actually makes.
def search_cost(root, target):
    cur, comparisons = root, 0
    while cur is not None:
        comparisons += 1
        if target == cur.data:
            return comparisons
        cur = cur.left if target < cur.data else cur.right
    return comparisons


def sorted_to_bst(a):
    if not a:
        return None
    m = len(a) // 2
    n = Node(a[m])
    n.left = sorted_to_bst(a[:m])
    n.right = sorted_to_bst(a[m + 1:])
    return n


values = list(range(1, 32))                 # 31 values, 1..31
balanced = sorted_to_bst(values)
skewed = None
for v in values:                            # inserted in sorted order -> a chain
    skewed = insert(skewed, v)

print()
print("n = 31 nodes. Comparisons needed to find the value 31:")
print("  balanced BST (height 5) :", search_cost(balanced, 31))
print("  skewed   BST (height 31):", search_cost(skewed, 31))
print("  -> O(log n) vs O(n): same data, same code, 6x the work.")
