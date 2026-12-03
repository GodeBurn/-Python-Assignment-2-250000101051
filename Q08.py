# Q08: Swap two numbers using arithmetic operators.


def main():
    try:
        a = int(input("Enter first number (a): "))
        b = int(input("Enter second number (b): "))
    except ValueError:
        print("Invalid input. Please enter valid integers.")
        return

    print(f"Before swapping: a = {a}, b = {b}")

    a = a + b
    b = a - b
    a = a - b

    print(f"After swapping: a = {a}, b = {b}")


if __name__ == "__main__":
    main()

