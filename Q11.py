# Q11: Compare two numbers using all relational operators.


def main():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
        return

    print(f"{a} == {b} : {a == b}")
    print(f"{a} != {b} : {a != b}")
    print(f"{a} > {b}  : {a > b}")
    print(f"{a} < {b}  : {a < b}")
    print(f"{a} >= {b} : {a >= b}")
    print(f"{a} <= {b} : {a <= b}")


if __name__ == "__main__":
    main()

