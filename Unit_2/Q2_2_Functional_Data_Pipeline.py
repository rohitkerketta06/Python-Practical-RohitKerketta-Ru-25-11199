
# Name: Rohit Kerketta
# ERP No.: RU-25-11199
# Unit: 2
# Question Number: 2.2
# Program: Functional Data Pipeline & Recursive Toolkit

# Global variable
total_operations = 0


# Recursive Fibonacci function
def fibonacci(n):
    global total_operations
    total_operations += 1

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Recursive factorial function
def factorial(n):
    global total_operations
    total_operations += 1

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# Recursive list sum
def list_sum(numbers):
    global total_operations
    total_operations += 1

    if len(numbers) == 0:
        return 0

    return numbers[0] + list_sum(numbers[1:])


# Recursive binary search
def binary_search(numbers, target, left, right):
    global total_operations
    total_operations += 1

    if left > right:
        return -1

    middle = (left + right) // 2

    if numbers[middle] == target:
        return middle

    elif numbers[middle] > target:
        return binary_search(numbers, target, left, middle - 1)

    else:
        return binary_search(numbers, target, middle + 1, right)


# Function with default arguments
def student_details(name, course="Python"):
    print("Name:", name)
    print("Course:", course)


# Function with keyword arguments
def calculate_bill(price, quantity):
    return price * quantity


# Local and global scope
def scope_demo():
    local_number = 10
    print("Local variable:", local_number)


# Main menu
while True:

    print("\n===== FUNCTIONAL DATA PIPELINE =====")
    print("1. Fibonacci Sequence")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Local and Global Scope")
    print("7. Data Transformation Pipeline")
    print("8. Total Operations")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        n = int(input("Enter number of terms: "))

        for i in range(n):
            print(fibonacci(i), end=" ")

        print()

    elif choice == "2":

        n = int(input("Enter a number: "))

        if n < 0:
            print("Factorial is not defined for negative numbers.")
        else:
            print("Factorial:", factorial(n))

    elif choice == "3":

        numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

        print("Sum:", list_sum(numbers))

    elif choice == "4":

        numbers = list(map(int, input("Enter sorted numbers: ").split()))
        target = int(input("Enter number to search: "))

        position = binary_search(numbers, target, 0, len(numbers) - 1)

        if position == -1:
            print("Element not found.")
        else:
            print("Element found at index:", position)

    elif choice == "5":

        name = input("Enter student name: ")

        student_details(name)
        student_details(name, course="Java")

        price = float(input("Enter price: "))
        quantity = int(input("Enter quantity: "))

        print("Bill amount:", calculate_bill(quantity=quantity, price=price))

    elif choice == "6":

        scope_demo()
        print("Global variable:", total_operations)

    elif choice == "7":

        numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

        # Remove negative numbers
        cleaned = list(filter(lambda x: x >= 0, numbers))

        # Extract even numbers
        even_numbers = list(filter(lambda x: x % 2 == 0, cleaned))

        # Square the even numbers
        squared_numbers = list(map(lambda x: x ** 2, even_numbers))

        # Apply 10% discount to squared values
        discounted_values = list(map(lambda x: x * 0.9, squared_numbers))

        print("Original List:", numbers)
        print("Cleaned List:", cleaned)
        print("Even Numbers:", even_numbers)
        print("Squared Values:", squared_numbers)
        print("After 10% Discount:", discounted_values)

    elif choice == "8":

        print("Total recursive operations executed:", total_operations)

    elif choice == "9":

        print("Exiting program...")
        break

    else:

        print("Invalid choice. Try again.")
        continue
