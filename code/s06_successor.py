# SUCCESSOR / PREDECESSOR / kth SMALLEST / FLOOR / CEIL -- all fall out of the
# fact that inorder is sorted.
from bt import sample_bst

root = sample_bst()          # 50 / 30,70 / 20,40,60,80


def inorder_successor(root, target):
    """Next larger value after `target`. Walk down remembering the last node
    where you turned LEFT -- that node is the best candidate so far."""
    succ, cur = None, root
    while cur is not None:
        if target < cur.data:
            succ = cur                    # cur could be the answer; try smaller
            cur = cur.left
        else:
            cur = cur.right               # cur is too small; go bigger
    return succ.data if succ else None


def inorder_predecessor(root, target):
    """Mirror image: remember the last node where you turned RIGHT."""
    pred, cur = None, root
    while cur is not None:
        if target > cur.data:
            pred = cur
            cur = cur.right
        else:
            cur = cur.left
    return pred.data if pred else None


def kth_smallest(root, k):
    """Inorder is sorted, so the kth node visited is the kth smallest (k>=1)."""
    stack, cur, count = [], root, 0
    while stack or cur:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        count += 1
        if count == k:
            return cur.data
        cur = cur.right
    return None                            # k bigger than the number of nodes


def floor_value(root, x):
    """Largest value <= x."""
    best, cur = None, root
    while cur:
        if cur.data == x:
            return x
        if cur.data < x:
            best = cur.data                # valid candidate, try to do better
            cur = cur.right
        else:
            cur = cur.left
    return best


def ceil_value(root, x):
    """Smallest value >= x."""
    best, cur = None, root
    while cur:
        if cur.data == x:
            return x
        if cur.data > x:
            best = cur.data
            cur = cur.left
        else:
            cur = cur.right
    return best


print("sorted order        :", [20, 30, 40, 50, 60, 70, 80])
print("successor of 40     :", inorder_successor(root, 40))
print("successor of 50     :", inorder_successor(root, 50))
print("successor of 80     :", inorder_successor(root, 80))
print("predecessor of 60   :", inorder_predecessor(root, 60))
print("predecessor of 20   :", inorder_predecessor(root, 20))
print("1st smallest        :", kth_smallest(root, 1))
print("4th smallest        :", kth_smallest(root, 4))
print("7th smallest        :", kth_smallest(root, 7))
print("floor(45) / ceil(45):", floor_value(root, 45), "/", ceil_value(root, 45))
print("floor(15) / ceil(85):", floor_value(root, 15), "/", ceil_value(root, 85))
