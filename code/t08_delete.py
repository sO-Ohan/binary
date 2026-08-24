# DELETING FROM A PLAIN BINARY TREE.
# Standard trick (keeps the tree complete, no ordering to preserve):
#   1. level-order scan to find the target node AND the deepest-rightmost node
#   2. copy the deepest node's data into the target
#   3. physically remove the deepest node
from collections import deque
from bt import sample_tree, levels

root = sample_tree()


def delete_node(root, target):
    if root is None:
        return None
    # special case: single node tree
    if root.left is None and root.right is None:
        return None if root.data == target else root

    target_node, deepest, deepest_parent = None, None, None
    q = deque([root])
    while q:                              # one full level-order sweep
        node = q.popleft()
        if node.data == target:
            target_node = node            # remember where to overwrite
        if node.left:
            deepest_parent, deepest = node, node.left
            q.append(node.left)
        if node.right:
            deepest_parent, deepest = node, node.right
            q.append(node.right)
    # after the loop `deepest` is the last node visited = deepest & rightmost

    if target_node is None:
        return root                       # value not present, nothing to do

    target_node.data = deepest.data       # step 2: overwrite the value
    if deepest_parent.right is deepest:   # step 3: unlink the deepest node
        deepest_parent.right = None
    else:
        deepest_parent.left = None
    return root


print("start      :", levels(root))
root = delete_node(root, 2)               # 7 (deepest rightmost) moves into 2's place
print("delete 2   :", levels(root))
root = delete_node(root, 6)               # 6 is now the deepest -> just removed
print("delete 6   :", levels(root))
root = delete_node(root, 99)              # absent -> unchanged
print("delete 99  :", levels(root))
