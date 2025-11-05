# E-commerce Customer Account Search System

# List of customer account IDs
customer_ids = [101, 205, 150, 320, 450, 390, 275, 410, 500]

# ---- a) LINEAR SEARCH ----
def linear_search(customer_ids, target):
    for i in range(len(customer_ids)):
        if customer_ids[i] == target:
            return i   # Return index if found
    return -1           # Return -1 if not found


# ---- b) BINARY SEARCH ----
def binary_search(sorted_ids, target):
    low = 0
    high = len(sorted_ids) - 1

    while low <= high:
        mid = (low + high) // 2   # Find middle index

        if sorted_ids[mid] == target:
            return mid   # Found
        elif sorted_ids[mid] < target:
            low = mid + 1   # Search right half
        else:
            high = mid - 1  # Search left half

    return -1   # Not found


# ---- MAIN PROGRAM ----
print("Customer Account ID Search System\n")

# User input
target = int(input("Enter the customer ID to search: "))

# Perform Linear Search
lin_index = linear_search(customer_ids, target)
if lin_index != -1:
    print(f"(Linear Search) Customer ID {target} found at position {lin_index}.")
else:
    print(f"(Linear Search) Customer ID {target} not found.")

# Perform Binary Search (need sorted list)+
sorted_ids = sorted(customer_ids)

bin_index = binary_search(sorted_ids, target)
if bin_index != -1:
    print(f"(Binary Search) Customer ID {target} found at position {bin_index} in the sorted list.")
else:
    print(f"(Binary Search) Customer ID {target} not found in the sorted list.")
