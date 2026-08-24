# Binary Trees & Binary Search Trees — quiz guide (Python)

A 22-page, self-contained study guide covering **binary trees** and **binary search trees**
in Python, with every concept explained from scratch, fully commented code, and the **real
output** of every program.

**→ [`guide.pdf`](guide.pdf)** — the guide.

## What's inside

| Part | Contents |
|---|---|
| I — Python first | classes & `__init__`, `None`, references vs copies, recursion & the call stack, stack vs queue |
| II — Binary tree | vocabulary, the 5 tree shapes, `Node` class, pre/in/post-order (recursive + iterative), level-order/BFS, height/size/leaves/sum/depth, search, insert, delete, mirror/identical/symmetric/balanced/diameter, array representation, paths & LCA |
| III — BST | the BST rule, insert, search, inorder = sorted, min/max, **delete (all 3 cases)**, validating a BST (the classic trap), successor/predecessor, kth smallest, floor/ceil, LCA & range queries, balancing & skew, rebuilding from preorder |
| IV — Cheat sheet | complexity table, formulas, 8 traps that cost marks, 7-question self-test with answers |

## Layout

```
guide.pdf     the study guide
guide.tex     its LaTeX source
code/         every example, runnable
out/          the captured output of each example (what the PDF shows)
```

## Running the code

```bash
cd code
python3 s04_delete.py     # BST delete, all three cases
```

Every file is standalone apart from `bt.py`, which holds the `Node` class and the two
sample trees used throughout:

```
      1                    50
    /   \                /    \
   2     3             30      70
  / \   / \           /  \    /  \
 4   5 6   7        20   40 60    80

 binary tree            BST
```

Regenerate the outputs and rebuild the PDF:

```bash
cd code && for f in *.py; do [ "$f" = bt.py ] || python3 "$f" > "../out/${f%.py}.txt"; done
cd .. && pdflatex guide.tex && pdflatex guide.tex
```

No dependencies — standard library only (`collections.deque`).
