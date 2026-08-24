# ARRAY REPRESENTATION -- a binary tree stored in a plain list, no Node objects.
# For the node at index i (0-based):
#     left  child -> 2*i + 1
#     right child -> 2*i + 2
#     parent      -> (i - 1) // 2
# Empty slots are stored as None. This is compact only for COMPLETE trees.
from bt import Node, levels

arr = [1, 2, 3, 4, 5, 6, 7]

print("index :", list(range(len(arr))))
print("value :", arr)
for i in range(len(arr)):
    left = 2 * i + 1
    right = 2 * i + 2
    lv = arr[left] if left < len(arr) else None
    rv = arr[right] if right < len(arr) else None
    parent = arr[(i - 1) // 2] if i > 0 else None
    print("  i=" + str(i), "value=" + str(arr[i]),
          "left=" + str(lv), "right=" + str(rv), "parent=" + str(parent))


def array_to_tree(arr, i=0):
    """Rebuild a linked-node tree from the array form."""
    if i >= len(arr) or arr[i] is None:
        return None
    node = Node(arr[i])
    node.left = array_to_tree(arr, 2 * i + 1)
    node.right = array_to_tree(arr, 2 * i + 2)
    return node


def tree_to_array(root):
    """Opposite direction: fill a list using the index rule."""
    out = []

    def place(node, i):
        if node is None:
            return
        while len(out) <= i:             # grow the list with None padding
            out.append(None)
        out[i] = node.data
        place(node.left, 2 * i + 1)
        place(node.right, 2 * i + 2)

    place(root, 0)
    return out


t = array_to_tree(arr)
print("array -> tree -> levels :", levels(t))
print("tree  -> array          :", tree_to_array(t))

# A tree with a gap: 3 has no left child, so index 5 holds None.
gappy = [1, 2, 3, 4, 5, None, 7]
g = array_to_tree(gappy)
print("gappy levels            :", levels(g))
print("gappy back to array     :", tree_to_array(g))
