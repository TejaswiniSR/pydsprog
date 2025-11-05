

from statistics import mode


members = {
    "M001": 3,
    "M002": 0,
    "M003": 5,
    "M004": 2,
    "M005": 0,
    "M006": 4
}

books = {
    "Book A": 12,
    "Book B": 8,
    "Book C": 20,
    "Book D": 5,
    "Book E": 20,
    "Book F": 7
}

# 1. Compute the average number of books borrowed by members
def average_books_borrowed(members):
    total = sum(members.values())
    count = len(members)
    return total / count if count > 0 else 0

# 2. Find book with highest and lowest borrowings
def highest_and_lowest_borrowed(books):
    highest = max(books, key=books.get)
    lowest = min(books, key=books.get)
    return highest, books[highest], lowest, books[lowest]

# 3. Count members who have not borrowed any books
def count_zero_borrowers(members):
    return sum(1 for borrow in members.values() if borrow == 0)

# 4. Find the most frequently borrowed book (mode of borrow counts)
def most_frequently_borrowed_book(books):
    borrow_counts = list(books.values())
    freq = mode(borrow_counts)  # mode() gives most frequent count
    most_frequent_books = [book for book, count in books.items() if count == freq]
    return most_frequent_books, freq



print("Library Borrowing Records\n")

# 1. Average borrowed
avg = average_books_borrowed(members)
print(f"Average books borrowed by all members: {avg:.2f}")

# 2. Highest and lowest
high_book, high_val, low_book, low_val = highest_and_lowest_borrowed(books)
print(f"Highest borrowed book: '{high_book}' with {high_val} borrowings")
print(f"Lowest borrowed book: '{low_book}' with {low_val} borrowings")

# 3. Zero borrowers
zero_count = count_zero_borrowers(members)
print(f"Number of members who haven't borrowed any books: {zero_count}")

# 4. Mode of borrow counts
most_freq_books, freq = most_frequently_borrowed_book(books)
print(f"Most frequently borrowed count: {freq}")
print("Books with this count:", ", ".join(most_freq_books))

