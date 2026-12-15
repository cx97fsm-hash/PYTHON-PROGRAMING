

print("================================")
print("       SIMPLE CALCULATOR")
print("================================")

while True:
    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    # Exit the calculator
    if choice == "5":
        print("Thank you for using the calculator!")
        break

    # Check if the choice is valid
    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice. Please try again.")
        continue

    # Take two numbers from the user
    try:
        number1 = float(input("Enter the first number: "))
        number2 = float(input("Enter the second number: "))
    except ValueError:
        print("Please enter valid numbers only.")
        continue

    # Perform the calculation
    if choice == "1":
        result = number1 + number2
        operation = "+"

    elif choice == "2":
        result = number1 - number2
        operation = "-"

    elif choice == "3":
        result = number1 * number2
        operation = "*"

    else:
        if number2 == 0:
            print("Error: Cannot divide by zero.")
            continue

        result = number1 / number2
        operation = "/"

    # Display the result
    print("\nResult:", number1, operation, number2, "=", result)
