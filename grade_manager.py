students = []


def get_grade(mark):
    """Return the letter grade based on the inclusive grading scale."""
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


def add_student():
    """Prompt for a student's name and mark, validate input, and store it."""
    while True:
        name = input("Enter student name: ").strip()
        if name:
            break
        print("Name cannot be empty. Please try again.")

    while True:
        raw_mark = input(f"Enter mark for {name} (0-100): ").strip()
        if not raw_mark:
            print("Mark cannot be empty. Please enter a number between 0 and 100.")
            continue
        try:
            mark = float(raw_mark)
            if mark < 0 or mark > 100:
                print("Invalid mark. Please enter a value between 0 and 100.")
                continue
            # Store as int if it's a whole number for cleaner table output
            if mark.is_integer():
                mark = int(mark)
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    grade = get_grade(mark)
    students.append({"name": name, "mark": mark, "grade": grade})
    print(f"Added {name} (Mark: {mark}, Grade: {grade}).\n")


def show_results():
    """Print an aligned table of students along with average, highest, and lowest marks."""
    if not students:
        print("\nNo students added yet. Add a student first.\n")
        return

    print("\n" + "-" * 32)
    print(f"{'Name':<15} {'Mark':<8} {'Grade':<6}")
    print("-" * 32)

    for s in students:
        print(f"{s['name']:<15} {s['mark']:<8} {s['grade']:<6}")

    marks = [s["mark"] for s in students]
    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print("-" * 32)
    print(f"Average: {average:.1f}")
    print(f"Highest: {highest}  Lowest: {lowest}")
    print("-" * 32 + "\n")


def main():
    """Main menu loop."""
    while True:
        print("=== Student Grade Manager ===")
        print("1. Add student")
        print("2. Show results")
        print("3. Quit")
        choice = input("Choose an option (1-3): ").strip().lower()

        if choice in ("1", "add"):
            add_student()
        elif choice in ("2", "show"):
            show_results()
        elif choice in ("3", "quit", "q"):
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.\n")


if __name__ == "__main__":
    main()