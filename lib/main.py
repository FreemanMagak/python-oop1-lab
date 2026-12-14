from book import Book
from coffee import Coffee

# Create a Book object
title = input("Enter book title: ")
page_count = input("Enter page count: ")

try:
    page_count = int(page_count)
except ValueError:
    pass

book = Book(title, page_count)

print("\nBook Details:")
print("Title:", book.title)
print("Page Count:", book.page_count)

book.turn_page()


# Create a Coffee object
size = input("\nEnter coffee size (Small, Medium, Large): ")
price = float(input("Enter coffee price: "))

coffee = Coffee(size, price)

print("\nCoffee Details:")
print("Size:", coffee.size)
print("Price:", coffee.price)

coffee.tip()

print("New Price:", coffee.price)