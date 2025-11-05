# from statistics import mode

# member = {
#     "anu" : 12,
#     "teu" : 20,
#     "kiknu" : 0,
#     "sonu" : 0,
#     "ishhu" : 3,
# }

# books = {
#     "math" : 4,
#     "history": 2,
#     "marathi":8,
#     "java":2,
#     "python":55,

# }

# #avg books borrow 

# def avg_books_borrow(member):
#     total = sum(member.values())
#     count = len(member)
#     return total / count if count > 0 else 0

# avg = avg_books_borrow(member)

# print(f"avg book : {avg}")


# #def highet  lowest book borrow 

# def highest_lowest_books_borrow(books):
#     highest = max(books ,  key = books.get)
#     lowest = min(books ,  key = books.get)
#     return highest, books[highest],lowest,books[lowest]

# highbook , highvalue , lowbook, lowvalue = highest_lowest_books_borrow(books)
# # print(f"books {highvalue}")

# print(f" highe books  {highbook} withe highe value {highvalue}")
# print(f" loebboks  {lowbook} withe low value {lowvalue}")


# #0 boorrow books

# def zero_books_borrowers(member):
#     return sum( 1 for borrow in member.values() if borrow == 0)

# zero = zero_books_borrowers(member)
# print(f"zerro books borrower {zero}") 


# #frequently boorow books

# def freq_borrow_books(books):
#     borrow_count  = list(books.values())
#     freq = mode(borrow_count)
#     most_freq_books =  [book for book , count in books.items() if count == freq ]
#     return most_freq_books , freq

# most_freq_books , freq = freq_borrow_books(books)

# print(f"{most_freq_books} and {freq} ")











# # ecoomercs
# coustomer_id = [1,2,3,4,5,6,7,8,9]


# def liner_sorting(coustomer_id, target):
#     for i in range(len(coustomer_id)):
#         if coustomer_id[i]== target:
#             return i
#     return -1

# def binary_search(sorted_id, target):
#     high = len(sorted_id) - 1
#     low = 0

#     while low <= high :
#          mid = low + high //2

#          if sorted_id[mid] == target: 
#              return mid 
#          elif sorted_id[mid] < target:
#              low =  mid +1 
#          else:    
#              high  =  mid - 1 
#     return -1     

 


# sorted_id = sorted(coustomer_id)

# target = int(input("enter a found number"))


# lin_index = liner_sorting(coustomer_id , target)

# if lin_index != -1 :
#     print(f" coustomer id { target}found at{lin_index}")
# else:
#      print(f" coustomer id { target} not found  ")

# bin_index =  binary_search(sorted_id, target)

# if bin_index != -1 :
#         print(f" coustomer id { target}found at{lin_index}")
# else:
#      print(f" coustomer id { target} not found  ")

# undoredo



