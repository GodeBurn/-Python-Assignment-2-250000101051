# Q27: Assign grades based on student marks using if-elif-else.


def main():
    try:
        marks = float(input("Enter student marks (0-100): "))
    except ValueError:
        print("Invalid input. Please enter numeric marks.")
        return

    if marks < 0 or marks > 100:
        print("Invalid input. Marks must be between 0 and 100.")
        return

    if marks >= 90:
        grade = "A+"
    elif marks >= 80:
        grade = "A"
    elif marks >= 70:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    elif marks >= 50:
        grade = "D"
    elif marks >= 40:
        grade = "E"
    else:
        grade = "F"

    print(f"Marks: {marks} -> Grade: {grade}")


if __name__ == "__main__":
    main()

