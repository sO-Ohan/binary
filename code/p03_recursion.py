# PREREQUISITE 3: recursion = a function that calls itself on a SMALLER problem.
# Every recursive function needs 2 parts:
#   1. BASE CASE     -> when to stop (otherwise infinite loop / RecursionError)
#   2. RECURSIVE STEP-> solve a smaller piece and combine

def countdown(n, depth=0):
    pad = "  " * depth
    print(pad + "enter countdown(" + str(n) + ")")
    if n == 0:                       # BASE CASE
        print(pad + "  base case hit")
        return 0
    result = n + countdown(n - 1, depth + 1)   # RECURSIVE STEP
    print(pad + "leave countdown(" + str(n) + ") -> " + str(result))
    return result


print("sum =", countdown(3))

# Read the trace above bottom-up: the DEEPEST call finishes FIRST, then the
# answers travel back up. A tree traversal behaves exactly the same way:
# the leaves finish before the root does.

# Recursion on a tree is natural because a tree is defined recursively:
#   "a tree is a node, plus a LEFT tree, plus a RIGHT tree"
# so the base case is almost always:  if node is None: return <empty answer>
