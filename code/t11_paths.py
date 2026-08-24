# PATHS: root-to-leaf, path to a value, and Lowest Common Ancestor.
from bt import sample_tree

root = sample_tree()


def all_root_to_leaf(node, path=None):
    """Collect every path from the root down to a leaf."""
    if path is None:
        path = []
    if node is None:
        return []
    path = path + [node.data]                 # NEW list -> no backtracking bugs
    if node.left is None and node.right is None:
        return [path]                         # reached a leaf: this path is done
    return all_root_to_leaf(node.left, path) + all_root_to_leaf(node.right, path)


def path_to(node, target, path=None):
    """Path from root to `target`, or None if the value is not in the tree."""
    if path is None:
        path = []
    if node is None:
        return None
    path = path + [node.data]
    if node.data == target:
        return path
    return (path_to(node.left, target, path)
            or path_to(node.right, target, path))


def lca(node, a, b):
    """Lowest Common Ancestor in a PLAIN binary tree (no ordering available).
    Idea: if a and b are found in different subtrees, THIS node is the answer."""
    if node is None:
        return None
    if node.data == a or node.data == b:
        return node                           # this node is one of them
    left = lca(node.left, a, b)
    right = lca(node.right, a, b)
    if left and right:                        # one target on each side
        return node
    return left if left else right            # both on the same side


print("all root-to-leaf paths:")
for p in all_root_to_leaf(root):
    print("   ", " -> ".join(str(x) for x in p))

print("path to 6  :", path_to(root, 6))
print("path to 99 :", path_to(root, 99))
print("LCA(4,5)   :", lca(root, 4, 5).data)
print("LCA(4,7)   :", lca(root, 4, 7).data)
print("LCA(2,4)   :", lca(root, 2, 4).data)
