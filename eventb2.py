# Real-time Event Processing System using Queue

class EventQueue:
    def __init__(self):
        self.queue = []  # list will represent our event queue

    # 1️⃣ Add an Event
    def add_event(self, event):
        self.queue.append(event)
        print(f"Event '{event}' added to the queue.")

    # 2️⃣ Process the Next Event (FIFO)
    def process_next_event(self):
        if not self.queue:
            print("No events to process.")
        else:
            event = self.queue.pop(0)  # remove first element
            print(f"Processing event: '{event}'")

    # 3️⃣ Display Pending Events
    def display_pending_events(self):
        if not self.queue:
            print("No pending events.")
        else:
            print("Pending Events:")
            for i, event in enumerate(self.queue, start=1):
                print(f"{i}. {event}")

    # 4️⃣ Cancel an Event
    def cancel_event(self, event):
        if event in self.queue:
            self.queue.remove(event)
            print(f"Event '{event}' has been canceled.")
        else:
            print(f"Event '{event}' not found in queue (it may have been processed).")


# ---- MAIN PROGRAM ----
event_system = EventQueue()

while True:
    print("\n--- Real-Time Event Processing System ---")
    print("1. Add an Event")
    print("2. Process Next Event")
    print("3. Display Pending Events")
    print("4. Cancel an Event")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        event = input("Enter event description: ")
        event_system.add_event(event)

    elif choice == "2":
        event_system.process_next_event()

    elif choice == "3":
        event_system.display_pending_events()

    elif choice == "4":
        event = input("Enter event to cancel: ")
        event_system.cancel_event(event)

    elif choice == "5":
        print("Exiting the event system...")
        break

    else:
        print("Invalid choice! Try again.")
