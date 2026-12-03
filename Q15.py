# Q15: Demonstrate bitwise AND, OR and XOR operators.


def main():
    try:
        a = int(input("Enter first integer: "))
        b = int(input("Enter second integer: "))
    except ValueError:
        print("Invalid input. Please enter valid integers.")
        return

    print(f"{a} & {b} (Bitwise AND) = {a & b}")
    print(f"{a} | {b} (Bitwise OR)  = {a | b}")
    print(f"{a} ^ {b} (Bitwise XOR) = {a ^ b}")


if __name__ == "__main__":
    main()

