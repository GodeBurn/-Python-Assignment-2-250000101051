# Q20: Evaluate expressions and demonstrate Python operator precedence.


def main():
    expr1 = 10 + 5 * 2
    expr2 = (10 + 5) * 2
    expr3 = 2 ** 3 * 4
    expr4 = 100 / 5 * 2
    expr5 = True or False and False

    print(f"10 + 5 * 2               = {expr1}")
    print(f"(10 + 5) * 2             = {expr2}")
    print(f"2 ** 3 * 4               = {expr3}")
    print(f"100 / 5 * 2              = {expr4}")
    print(f"True or False and False  = {expr5}")


if __name__ == "__main__":
    main()

