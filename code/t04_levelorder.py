# LEVEL-ORDER TRAVERSAL (Breadth First Search) -- uses a QUEUE, not recursion.
from collections import deque
from bt import sample_tree

root = sample_tree()


def level_order(root):
    """Visit every node top-to-bottom, left-to-right."""
    if root is None:
        return []
    out = []
    q = deque([root])                  # start with just the root in the queue
    while q:
        node = q.popleft()             # FIFO: oldest node leaves first
        out.append(node.data)
        if node.left:
            q.append(node.left)        # children go to the BACK of the queue
        if node.right:
            q.append(node.right)
    return out


def level_order_by_levels(root):
    """Same walk, but grouped one list per level. The trick: len(q) BEFORE the
    inner loop is exactly how many nodes are on the current level."""
    if root is None:
        return []
    levels, q = [], deque([root])
    while q:
        count = len(q)                 # freeze the size of THIS level
        this_level = []
        for _ in range(count):
            node = q.popleft()
            this_level.append(node.data)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        levels.append(this_level)
    return levels


print("level order      :", level_order(root))
print("grouped by level :", level_order_by_levels(root))
for i, lv in enumerate(level_order_by_levels(root)):
    print("  level", i, "->", lv)

# Height for free: number of levels == height (counted in nodes).
print("number of levels :", len(level_order_by_levels(root)))
