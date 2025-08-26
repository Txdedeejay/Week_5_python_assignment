"""
Week 5 Assignment

Author: [Itumeleng Mokebe]
Date: August 26, 2025
"""

# Assignment 1: Design Your Own Class!

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def read(self):
        print(f"You are reading '{self.title}' by {self.author}.")

    def info(self):
        return f"'{self.title}' by {self.author}, {self.pages} pages."

# Inheritance layer
class EBook(Book):
    def __init__(self, title, author, pages, file_size):
        super().__init__(title, author, pages)
        self.file_size = file_size  # in MB

    def info(self):
        return f"'{self.title}' by {self.author}, {self.pages} pages, {self.file_size}MB (eBook)."

    def download(self):
        print(f"Downloading '{self.title}'... Done!")

# Activity 2: Polymorphism Challenge!

class Vehicle:
    def move(self):
        print("The vehicle moves.")

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")

def greet_user(name):
    """
    Greets the user by name.
    """
    return f"Hello, {name}! Welcome to Week 5 Assignment."

def add_numbers(a, b):
    """
    Returns the sum of two numbers.
    """
    return a + b

# Activity 2: Find the largest number in a list
def find_largest(numbers):
    """
    Returns the largest number in a list.
    """
    if not numbers:
        return None
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    return largest

def main():
    # Assignment 1 usage
    print("=== Assignment 1: Book and EBook ===")
    book1 = Book("The Alchemist", "Paulo Coelho", 208)
    ebook1 = EBook("Digital Fortress", "Dan Brown", 356, 2.5)

    book1.read()
    print(book1.info())
    ebook1.read()
    print(ebook1.info())
    ebook1.download()

    print("\n=== Activity 2: Polymorphism Challenge ===")
    vehicles = [Car(), Plane(), Boat()]
    for v in vehicles:
        v.move()

    # Activity 1 usage
    user_name = input("Enter your name: ")
    print(greet_user(user_name))

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    print(f"The sum is: {add_numbers(num1, num2)}")

    # Activity 2 usage
    numbers_input = input("Enter numbers separated by spaces: ")
    numbers_list = [float(num) for num in numbers_input.split()]
    largest = find_largest(numbers_list)
    print(f"The largest number is: {largest}")

if __name__ == "__main__":
    main()