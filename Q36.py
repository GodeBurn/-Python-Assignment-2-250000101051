# Q36: Reverse a given integer using a while loop.


def main():
    try:
        num = int(input("Enter an integer: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return

    is_negative = num < 0
    temp = abs(num)
    reversed_num = 0

    while temp > 0:
        digit = temp % 10
        reversed_num = reversed_num * 10 + digit
        temp //= 10

    if is_negative:
        reversed_num = -reversed_num

    print(f"Reversed integer: {reversed_num}")


if __name__ == "__main__":
    main()

