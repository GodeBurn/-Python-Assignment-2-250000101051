# Q01: Perform addition, subtraction, multiplication and division on two numbers.


def main():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
        return

    print(f"Addition: {num1 + num2}")
    print(f"Subtraction: {num1 - num2}")
    print(f"Multiplication: {num1 * num2}")

    if num2 != 0:
        print(f"Division: {num1 / num2}")
    else:
        print("Division: Undefined (cannot divide by zero)")


if __name__ == "__main__":
    main()

