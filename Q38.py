# Q38: Calculate the sum of digits of a given number.


def main():
    try:
        num = int(input("Enter an integer: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return

    temp = abs(num)
    digit_sum = 0

    while temp > 0:
        digit_sum += temp % 10
        temp //= 10

    print(f"Sum of digits of {num}: {digit_sum}")


if __name__ == "__main__":
    main()

