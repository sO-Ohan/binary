# BST SEARCH -- the whole point of a BST. One comparison eliminates a subtree.
from bt import sample_bst

root = sample_bst()          # 50 / 30,70 / 20,40,60,80


def search(node, target):
    if node is None:
        return None                      # fell off the tree -> not present
    if target == node.data:
        return node                      # found it
    if target < node.data:
        return search(node.left, target)   # go LEFT only
    return search(node.right, target)      # go RIGHT only


def search_iterative(root, target):
    cur = root
    while cur is not None:
        if target == cur.data:
            return cur
        cur = cur.left if target < cur.data else cur.right
    return None


def search_traced(root, target):
    """Same search, printing the comparison path so you can see the halving."""
    cur, steps = root, []
    while cur is not None:
        steps.append(str(cur.data))
        if target == cur.data:
            print("  looking for", target, "->", " -> ".join(steps), "FOUND")
            return cur
        cur = cur.left if target < cur.data else cur.right
    print("  looking for", target, "->", " -> ".join(steps), "NOT FOUND")
    return None


print("search(60)      :", search(root, 60).data)
print("search(45)      :", search(root, 45))
print("iterative(20)   :", search_iterative(root, 20).data)
print("traces:")
search_traced(root, 60)
search_traced(root, 20)
search_traced(root, 45)

# Only 3 comparisons for 7 nodes. With n nodes and a balanced BST the cost is
# O(log n). If the BST is skewed (see the end of this guide) it degrades to O(n).
