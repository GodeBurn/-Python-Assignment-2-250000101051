# Q06: Demonstrate the difference between / and // operators.


def main():
    try:
        num1 = int(input("Enter first integer: "))
        num2 = int(input("Enter second integer: "))
    except ValueError:
        print("Invalid input. Please enter valid integers.")
        return

    if num2 == 0:
        print("Error: Cannot divide by zero.")
        return

    true_div = num1 / num2
    floor_div = num1 // num2

    print(f"True Division ({num1} / {num2}): {true_div}")
    print(f"Floor Division ({num1} // {num2}): {floor_div}")


if __name__ == "__main__":
    main()

