# Q04: Demonstrate all compound assignment operators.

def main():
    try:
        a = int(input("Enter an initial integer: "))
        b = int(input("Enter an operand integer (non-zero): "))
    except ValueError:
        print("Invalid input. Please enter valid integers.")
        return

    if b <= 0:
        print("Error: Operand must be positive for division and shift assignments.")
        return

    print("Arithmetic Operations:")

    print(f"{a} + {b} = {a + b}")
    print(f"{a} - {b} = {a - b}")
    print(f"{a} * {b} = {a * b}")
    print(f"{a} / {b} = {a / b}")
    print(f"{a} // {b} = {a // b}")
    print(f"{a} % {b} = {a % b}")
    print(f"{a} ** {b} = {a ** b}")

    print("Bitwise Operations:")
    print(f"{a} & {b} = {a & b}")
    print(f"{a} | {b} = {a | b}")
    print(f"{a} ^ {b} = {a ^ b}")
    print(f"{a} << {b} = {a << b}")
    print(f"{a} >> {b} = {a >> b}")

main()