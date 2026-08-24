# PREREQUISITE 4: the two containers every tree algorithm uses.

# STACK = Last In First Out (LIFO). A plain Python list is a stack.
stack = []
stack.append('A')          # push
stack.append('B')
stack.append('C')
print("stack:", stack)
print("pop ->", stack.pop())   # removes the LAST item
print("after:", stack)

# QUEUE = First In First Out (FIFO). Use collections.deque (fast at both ends).
from collections import deque

q = deque()
q.append('A')              # enqueue at the back
q.append('B')
q.append('C')
print("queue:", list(q))
print("popleft ->", q.popleft())   # removes the FIRST item
print("after:", list(q))

# RULE OF THUMB
#   Stack -> Depth First  (go deep first): preorder / inorder / postorder
#   Queue -> Breadth First(go level by level): level-order traversal
# `while q:` is True while the queue still has items, False when it is empty.
