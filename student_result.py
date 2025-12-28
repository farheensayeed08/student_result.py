def calculate_grade(percentage):
    if percentage >= 85:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 40:
        return "C"
    else:
        return "Fail"


def get_marks(sub_name):
    while True:
        marks = int(input(f"Enter marks for {sub_name} (0-100): "))
        if 0 <= marks <= 100:
            return marks
        else:
            print("Invalid marks! Please enter between 0 and 100.")


def main():
    print("=== Student Result System by Farheen ===")

    name = input("Enter student name: ")

    s1 = get_marks("Sub 1")
    s2 = get_marks("Sub 2")
    s3 = get_marks("Sub 3")

    total = s1 + s2 + s3
    percentage = total / 3
    grade = calculate_grade(percentage)

    print("\n--- Result ---")
    print("Name:", name)
    print("Total Marks:", total)
    print("Percentage:", round(percentage, 2))
    print("Grade:", grade)


main()
