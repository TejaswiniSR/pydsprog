# Expression Tree from Prefix Expression
# Perform Postorder Traversal (Non-Recursive)
# and Delete the Tree

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

# Function to check if a character is an operator
def is_operator(c):
    return c in ['+', '-', '*', '/', '^']

# 1️⃣ Construct Expression Tree from Prefix Expression
def construct_tree(prefix_expr):
    stack = []
    # Traverse prefix expression in reverse order
    for ch in reversed(prefix_expr):
        node = Node(ch)
        if is_operator(ch):
            # Pop two operands for the operator
            node.left =  stack.pop()
            node.right = stack.pop()
        stack.append(node)
    return stack[-1]  # Root of the tree

# 2️⃣ Postorder Traversal (Non-Recursive)
def postorder_non_recursive(root):
    if root is None:
        return []

    stack1, stack2 = [root], []

    while stack1:
        node = stack1.pop()
        stack2.append(node)

        if node.left:
            stack1.append(node.left)
        if node.right:
            stack1.append(node.right)

    # Postorder is the reverse of stack2
    return [node.value for node in reversed(stack2)]

# 3️⃣ Delete the entire tree
def delete_tree(root):
    if root is None:
        return None
    root.left = delete_tree(root.left)
    root.right = delete_tree(root.right)
    del root
    return None

# ---- MAIN PROGRAM ----
prefix = input("Enter prefix expression: ")

# Step 1: Construct expression tree
root = construct_tree(prefix)
print("\nExpression tree constructed successfully!")

# Step 2: Postorder traversal (Non-Recursive)
postorder_result = postorder_non_recursive(root)
print("Postorder traversal (non-recursive):", ''.join(postorder_result))

# Step 3: Delete the tree
root = delete_tree(root)
print("Expression tree deleted successfully.")
