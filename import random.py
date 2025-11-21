import random
import string

print("Welcome to the Utility Program")

while True:
    print("\nSelect an option:")
    print("1. Calculator")
    print("2. Password Generator")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nCalculator")
        print("Operations: +  -  *  /")
        n1 = float(input("Enter first number: "))
        op = input("Enter operation: ")
        n2 = float(input("Enter second number: "))

        if op == "+":
            print("Result:", n1 + n2)
        elif op == "-"
            print("Result:", n1 - n2)
        elif op == "*":
            print("Result:", n1 * n2)
        elif op == "/":
            if n2 != 0:
                print("Result:", n1 / n2)
            else:
                print("Division by zero is not allowed")
        else:
            print("Invalid operation")

    elif choice == "2":
        print("\nPassword Generator")
        length = int(input("Enter password length: "))
        letters = string.ascii_letters + string.digits + string.punctuation
        password = "".join(random.choice(letters) for _ in range(length))
        print("Generated Password:", password)

    elif choice == "3":
        print("Thank you for using the program")
        break

    else:
        print("Invalid choice")