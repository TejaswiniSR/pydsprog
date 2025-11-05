# Hash Table using Division Method & Linear Probing

class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [None] * size  # empty table
        self.DELETED = "<deleted>"  # marker for deleted cells

    # 🔹 Hash Function (Division Method)
    def hash_function(self, key):
        return key % self.size

    # 1️⃣ Insert Operation
    def insert(self, key):
        index = self.hash_function(key)
        original_index = index
        while self.table[index] not in (None, self.DELETED):
            if self.table[index] == key:
                print(f"Key {key} already exists at index {index}.")
                return
            index = (index + 1) % self.size
            if index == original_index:
                print("Hash table is full! Cannot insert.")
                return
        self.table[index] = key
        print(f"Inserted key {key} at index {index}.")

    # 2️⃣ Search Operation
    def search(self, key):
        index = self.hash_function(key)
        original_index = index
        while self.table[index] is not None:
            if self.table[index] == key:
                print(f"Key {key} found at index {index}.")
                return index
            index = (index + 1) % self.size
            if index == original_index:
                break
        print(f"Key {key} not found.")
        return None

    # 3️⃣ Delete Operation
    def delete(self, key):
        index = self.search(key)
        if index is not None:
            self.table[index] = self.DELETED
            print(f"Key {key} deleted from index {index}.")
        else:
            print(f"Key {key} not found; cannot delete.")

    # 4️⃣ Display Table
    def display(self):
        print("\nCurrent Hash Table:")
        for i, val in enumerate(self.table):
            print(f"Index {i}: {val}")
        print()

# ---- MAIN PROGRAM ----
hash_table = HashTable()

while True:
    print("\n--- Hash Table Menu ---")
    print("1. Insert Key")
    print("2. Search Key")
    print("3. Delete Key")
    print("4. Display Table")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        key = int(input("Enter key (integer): "))
        hash_table.insert(key)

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
