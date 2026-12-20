
# Name: Rohit Kerketta
# ERP No.: RU-25-11199
# Unit: 2
# Question Number: 2.3
# Program: Fault-Tolerant Scientific Calculator & Logger

import math

# Custom exception
class NegativeSqrtError(Exception):
    pass


# Store calculation history
history = []


# Calculator function
def calculator():

    while True:

        print("\n===== SCIENTIFIC CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Logarithm")
        print("8. Sine")
        print("9. Cosine")
        print("10. Tangent")
        print("11. Show History")
        print("12. Exit")

        choice = input("Enter your choice: ")

        if choice == "12":
            print("Exiting calculator...")
            break

        try:

            if choice in ["1", "2", "3", "4", "5"]:

                first = float(input("Enter first number: "))
                second = float(input("Enter second number: "))

                if choice == "1":
                    result = first + second
                    operation = "Addition"

                elif choice == "2":
                    result = first - second
                    operation = "Subtraction"

                elif choice == "3":
                    result = first * second
                    operation = "Multiplication"

                elif choice == "4":
                    if second == 0:
                        raise ZeroDivisionError("Cannot divide by zero.")

                    result = first / second
                    operation = "Division"

                else:
                    result = first ** second
                    operation = "Power"

            elif choice == "6":

                number = float(input("Enter number: "))

                if number < 0:
                    raise NegativeSqrtError("Square root of negative number is not allowed.")

                result = math.sqrt(number)
                operation = "Square Root"

            elif choice == "7":

                number = float(input("Enter number: "))
                result = math.log(number)
                operation = "Logarithm"

            elif choice in ["8", "9", "10"]:

                number = float(input("Enter angle in degrees: "))
                angle = math.radians(number)

                if choice == "8":
                    result = math.sin(angle)
                    operation = "Sine"

                elif choice == "9":
                    result = math.cos(angle)
                    operation = "Cosine"

                else:
                    result = math.tan(angle)
                    operation = "Tangent"

            elif choice == "11":

                print("\n----- CALCULATION HISTORY -----")

                if len(history) == 0:
                    print("No calculations available.")
                else:
                    for item in history:
                        print(item)

                continue

            else:

                print("Invalid choice.")
                continue

            if not math.isfinite(result):
                raise OverflowError("Result is too large or invalid.")

            print("Result:", result)

            # Save valid calculation
            history.append((operation, result))

        except ValueError:
            print("Error: Please enter valid numeric values.")

        except ZeroDivisionError as error:
            print("Error:", error)

        except NegativeSqrtError as error:
            print("Error:", error)

        except OverflowError as error:
            print("Error:", error)

        except (ValueError, OverflowError) as error:
            print("Math error:", error)

        except Exception as error:
            print("Unexpected error:", error)

        else:
            if 'result' in locals() and math.isfinite(result):
                print("Calculation completed successfully.")

        finally:
            print("Audit Status: Calculation attempt recorded.")


# Start calculator
calculator()
