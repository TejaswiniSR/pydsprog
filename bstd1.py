# Binary Search Tree Implementation in Python

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    # 1️⃣ INSERT Operation
    def insert(self, root, key):
        if root is None:
            return Node(key)
        if key < root.key:
            root.left = self.insert(root.left, key)
        elif key > root.key:
            root.right = self.insert(root.right, key)
        return root

    def insert_key(self, key):
        self.root = self.insert(self.root, key)
        print(f"Inserted {key} into the BST.")

    # 2️⃣ SEARCH Operation
    def search(self, root, key):
        if root is None:
            return None
        if root.key == key:
            return root
        elif key < root.key:
            return self.search(root.left, key)
        else:
            return self.search(root.right, key)

    def search_key(self, key):
        result = self.search(self.root, key)
        if result:
            print(f"Key {key} found in the BST.")
        else:
            print(f"Key {key} not found in the BST.")

    # 3️⃣ DELETE Operation
    def delete(self, root, key):
        if root is None:
            return root

        if key < root.key:
            root.left = self.delete(root.left, key)
        elif key > root.key:
            root.right = self.delete(root.right, key)
        else:
            # Node found
            # Case 1: No child
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            # Case 2: Two children
            min_val = self.min_value_node(root.right)
            root.key = min_val.key
            root.right = self.delete(root.right, min_val.key)
        return root

    def delete_key(self, key):
        self.root = self.delete(self.root, key)
        print(f"Deleted {key} from BST (if it existed).")

    def min_value_node(self, node):
        current = node
        while current.left:
            current = current.left
        return current

    # 4️⃣ DISPLAY (Traversals)
    def inorder(self, root):
        return [] if root is None else self.inorder(root.left) + [root.key] + self.inorder(root.right)

    def preorder(self, root):
        return [] if root is None else [root.key] + self.preorder(root.left) + self.preorder(root.right)

    def postorder(self, root):
        return [] if root is None else self.postorder(root.left) + self.postorder(root.right) + [root.key]

    def display(self):
        print("\n--- BST Traversals ---")
        print("Inorder (Sorted):", self.inorder(self.root))
        print("Preorder:", self.preorder(self.root))
        print("Postorder:", self.postorder(self.root))
        print("----------------------")

# ---- MAIN PROGRAM ----
bst = BST()

while True:
    print("\n--- Binary Search Tree Menu ---")
    print("1. Insert Key")
    print("2. Search Key")
    print("3. Delete Key")
    print("4. Display BST")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        key = int(input("Enter key to insert: "))
        bst.insert_key(key)

    elif choice == "2":
        key = int(input("Enter key to search: "))
        bst.search_key(key)

    elif choice == "3":
        key = int(input("Enter key to delete: "))
        bst.delete_key(key)

    elif choice == "4":
        bst.display()

    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Try again.")
