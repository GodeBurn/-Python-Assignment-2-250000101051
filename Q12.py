# Q12: Demonstrate AND, OR and NOT logical operators.


def main():
    try:
        a = int(input("Enter first integer: "))
        b = int(input("Enter second integer: "))
    except ValueError:
        print("Invalid input. Please enter valid integers.")
        return

    cond1 = a > 0
    cond2 = b > 0

    print(f"({a} > 0) and ({b} > 0) : {cond1 and cond2}")
    print(f"({a} > 0) or ({b} > 0)  : {cond1 or cond2}")
    print(f"not ({a} > 0)           : {not cond1}")


if __name__ == "__main__":
    main()

