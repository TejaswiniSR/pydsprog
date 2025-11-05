# Real-time Undo/Redo System using Stack

class TextEditor:
    def __init__(self):
        self.undo_stack = []  # Stack to store document states
        self.redo_stack = []  # Stack to store undone states
        self.current_state = ""  # Current document text

    # 1️⃣ Make a Change
    def make_change(self, new_text):
        self.undo_stack.append(self.current_state)  # Save current state before changing
        self.current_state = new_text               # Apply the new change
        self.redo_stack.clear()                     # Clear redo history
        print(f"Change made: '{new_text}'")

    # 2️⃣ Undo Action
    def undo_action(self):
        if not self.undo_stack:
            print("No changes to undo.")
            return
        self.redo_stack.append(self.current_state)  # Save current state to redo stack
        self.current_state = self.undo_stack.pop()  # Revert to last state
        print("Undo performed.")

    # 3️⃣ Redo Action
    def redo_action(self):
        if not self.redo_stack:
            print("No actions to redo.")
            return
        self.undo_stack.append(self.current_state)  # Save current state to undo stack
        self.current_state = self.redo_stack.pop()  # Restore most recently undone state
        print("Redo performed.")

    # 4️⃣ Display Document State
    def display_document(self):
        print(f"Current Document: '{self.current_state}'")


# ---- MAIN PROGRAM ----
editor = TextEditor()

while True:
    print("\n--- Text Editor ---")
    print("1. Make a Change")
    print("2. Undo")
    print("3. Redo")
    print("4. Display Document")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        text = input("Enter new document text: ")
        editor.make_change(text)
    elif choice == "2":
        editor.undo_action()
    elif choice == "3":
        editor.redo_action()
    elif choice == "4":
        editor.display_document()
    elif choice == "5":
        print("Exiting editor...")
        break
    else:
        print("Invalid choice! Try again.")
