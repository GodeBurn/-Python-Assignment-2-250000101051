# Q16: Demonstrate left-shift and right-shift operators.


def main():
    try:
        num = int(input("Enter an integer: "))
        shift = int(input("Enter number of bit positions to shift: "))
    except ValueError:
        print("Invalid input. Please enter valid integers.")
        return

    if shift < 0:
        print("Error: Shift count cannot be negative.")
        return

    print(f"{num} << {shift} (Left Shift)  = {num << shift}")
    print(f"{num} >> {shift} (Right Shift) = {num >> shift}")


if __name__ == "__main__":
    main()

