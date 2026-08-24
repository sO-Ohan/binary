# THE THREE DEPTH-FIRST TRAVERSALS. Only ONE line moves position.
from bt import sample_tree

root = sample_tree()


def preorder(node):        # ROOT -> Left -> Right
    if node is None:               # base case: nothing to do for an empty spot
        return
    print(node.data, end=" ")      # visit FIRST
    preorder(node.left)
    preorder(node.right)


def inorder(node):         # Left -> ROOT -> Right
    if node is None:
        return
    inorder(node.left)
    print(node.data, end=" ")      # visit in the MIDDLE
    inorder(node.right)


def postorder(node):       # Left -> Right -> ROOT
    if node is None:
        return
    postorder(node.left)
    postorder(node.right)
    print(node.data, end=" ")      # visit LAST


print("Preorder  (Root,L,R):", end=" "); preorder(root);  print()
print("Inorder   (L,Root,R):", end=" "); inorder(root);   print()
print("Postorder (L,R,Root):", end=" "); postorder(root); print()


# Same thing, but RETURNING a list instead of printing (exams often want this).
def preorder_list(node):
    if node is None:
        return []                              # empty answer for an empty tree
    return [node.data] + preorder_list(node.left) + preorder_list(node.right)


def inorder_list(node):
    if node is None:
        return []
    return inorder_list(node.left) + [node.data] + inorder_list(node.right)


def postorder_list(node):
    if node is None:
        return []
    return postorder_list(node.left) + postorder_list(node.right) + [node.data]


print("as lists ->", preorder_list(root), inorder_list(root), postorder_list(root))
