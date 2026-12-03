# Q10: Calculate the sum of the digits of a two-digit number.


def main():
    try:
        num = int(input("Enter a two-digit integer: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return

    if not (10 <= abs(num) <= 99):
        print("Invalid input. Please enter a two-digit number (10 to 99).")
        return

    positive_num = abs(num)
    tens_digit = positive_num // 10
    ones_digit = positive_num % 10
    digit_sum = tens_digit + ones_digit

    print(f"Tens digit: {tens_digit}, Ones digit: {ones_digit}")
    print(f"Sum of digits: {digit_sum}")


if __name__ == "__main__":
    main()

