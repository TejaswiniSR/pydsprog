# Hash Table Implementation using Division Method and Chaining

class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]  # list of lists for chaining

    # 🔹 Hash Function (Division Method)
    def hash_function(self, key):
        return key % self.size

    # 1️⃣ Insert Operation
    def insert(self, key, value):
        index = self.hash_function(key)
        # Check if key already exists, then update
        for pair in self.table[index]:
            if pair[0] == key:
                pair[1] = value
                print(f"Updated key {key} with new value '{value}'.")
                return
        # If key not found, append new pair
        self.table[index].append([key, value])
        print(f"Inserted key {key} with value '{value}' at index {index}.")

    # 2️⃣ Search Operation
    def search(self, key):
        index = self.hash_function(key)
        for pair in self.table[index]:
            if pair[0] == key:
                print(f"Key {key} found at index {index} with value '{pair[1]}'.")
                return pair[1]
        print(f"Key {key} not found.")
        return None

    # 3️⃣ Delete Operation
    def delete(self, key):
        index = self.hash_function(key)
        for pair in self.table[index]:
            if pair[0] == key:
                self.table[index].remove(pair)
                print(f"Key {key} deleted from index {index}.")
                return
        print(f"Key {key} not found; nothing to delete.")

    # 🖨 Display Hash Table
    def display(self):
        print("\nCurrent Hash Table:")
        for i in range(self.size):
            print(f"Index {i}: {self.table[i]}")

# ---- MAIN PROGRAM ----
hash_table = HashTable()

while True:
    print("\n--- Hash Table Menu ---")
    print("1. Insert Key-Value Pair")
    print("2. Search Key")
    print("3. Delete Key")
    print("4. Display Table")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        key = int(input("Enter key (integer): "))
        value = input("Enter value: ")
        hash_table.insert(key, value)

    elif choice == "2":
        key = int(input("Enter key to search: "))
        hash_table.search(key)

    elif choice == "3":
        key = int(input("Enter key to delete: "))
        hash_table.delete(key)

    elif choice == "4":
        hash_table.display()

    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Try again.")
