# Q07: Calculate the result of an arithmetic expression using multiple operators.


def main():
    try:
        a = int(input("Enter integer a: "))
        b = int(input("Enter integer b: "))
        c = int(input("Enter integer c: "))
    except ValueError:
        print("Invalid input. Please enter valid integers.")
        return

    result = (a + b) * c - a * 2 + (c ** 2) // 2

    print(f"Expression: ({a} + {b}) * {c} - {a} * 2 + ({c} ** 2) // 2")
    print(f"Result: {result}")


if __name__ == "__main__":
    main()

