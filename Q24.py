# Q24: Find the greatest among three numbers.


def main():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        c = float(input("Enter third number: "))
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
        return

    if a >= b and a >= c:
        greatest = a
    elif b >= a and b >= c:
        greatest = b
    else:
        greatest = c

    print(f"The greatest number is {greatest}.")


if __name__ == "__main__":
    main()

