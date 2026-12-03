# Q47: Demonstrate the use of the pass statement inside a loop.


def main():
    for num in range(1, 6):
        if num == 3:
            pass
            print("Skipped special handling for 3 using pass.")
        else:
            print(f"Processing number: {num}")


if __name__ == "__main__":
    main()

