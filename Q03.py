# Q03: Calculate the remainder without using the modulus operator.


def main():
    try:
        dividend = int(input("Enter the dividend (integer): "))
        divisor = int(input("Enter the divisor (integer): "))
    except ValueError:
        print("Invalid input. Please enter valid integers.")
        return

    if divisor == 0:
        print("Error: Divisor cannot be zero.")
        return

    quotient = dividend // divisor
    remainder = dividend - (quotient * divisor)

    print(f"Quotient: {quotient}")
    print(f"Remainder: {remainder}")


if __name__ == "__main__":
    main()

