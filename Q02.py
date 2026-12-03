# Q02: Demonstrate floor division and modulus operators.


def main():
    try:
        dividend = int(input("Enter the dividend (integer): "))
        divisor = int(input("Enter the divisor (integer): "))
    except ValueError:
        print("Invalid input. Please enter valid integers.")
        return

    if divisor == 0:
        print("Error: Cannot divide or take modulus by zero.")
        return

    floor_div = dividend // divisor
    modulus = dividend % divisor

    print(f"Floor Division ({dividend} // {divisor}): {floor_div}")
    print(f"Modulus ({dividend} % {divisor}): {modulus}")


if __name__ == "__main__":
    main()

