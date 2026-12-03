# Q34: Calculate the factorial of a given number using a loop.


def main():
    try:
        num = int(input("Enter a non-negative integer: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return

    if num < 0:
        print("Error: Factorial is not defined for negative numbers.")
        return

    factorial = 1
    for i in range(2, num + 1):
        factorial *= i

    print(f"Factorial of {num} is {factorial}.")


if __name__ == "__main__":
    main()

