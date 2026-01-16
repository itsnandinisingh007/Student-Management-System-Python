import os

FILE_NAME = "students.txt"


def roll_exists(roll):
    if not os.path.exists(FILE_NAME):
        return False
    with open(FILE_NAME, "r") as f:
        for line in f:
            if line.strip():
                if line.split(",")[1] == roll:
                    return True
    return False


def add_student():
    name = input("Enter name: ").strip()
    roll = input("Enter roll: ").strip()
    course = input("Enter course: ").strip()

    if not name or not roll or not course:
        print("All fields are required!")
        return

    if roll_exists(roll):
        print("Roll already exists!")
        return

    with open(FILE_NAME, "a") as f:
        f.write(f"{name},{roll},{course}\n")

    print("Student added successfully!")


def view_students():
    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    with open(FILE_NAME, "r") as f:
        data = f.readlines()

    if not data:
        print("No records found.")
        return

    print("\n{:<20} {:<10} {:<20}".format("Name", "Roll", "Course"))
    print("-" * 50)

    for line in data:
        if line.strip():
            name, roll, course = line.strip().split(",")
            print("{:<20} {:<10} {:<20}".format(name, roll, course))


def search_student():
    roll = input("Enter roll to search: ").strip()

    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    found = False
    with open(FILE_NAME, "r") as f:
        for line in f:
            if line.strip():
                name, r, course = line.strip().split(",")
                if r == roll:
                    print(f"Found -> Name: {name}, Course: {course}")
                    found = True

    if not found:
        print("Student not found.")


def delete_student():
    roll = input("Enter roll to delete: ").strip()

    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    with open(FILE_NAME, "r") as f:
        lines = f.readlines()

    with open(FILE_NAME, "w") as f:
        deleted = False
        for line in lines:
            if line.strip() and line.split(",")[1] != roll:
                f.write(line)
            else:
                if line.strip():
                    deleted = True

    if deleted:
        print("Student deleted successfully.")
    else:
        print("Roll not found.")


def update_student():
    roll = input("Enter roll to update: ").strip()

    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    with open(FILE_NAME, "r") as f:
        lines = f.readlines()

    updated = False
    with open(FILE_NAME, "w") as f:
        for line in lines:
            if line.strip():
                name, r, course = line.strip().split(",")
                if r == roll:
                    new_name = input("Enter new name: ").strip()
                    new_course = input("Enter new course: ").strip()

                    if not new_name:
                        new_name = name
                    if not new_course:
                        new_course = course

                    f.write(f"{new_name},{r},{new_course}\n")
                    updated = True
                else:
                    f.write(line)

    if updated:
        print("Student updated successfully.")
    else:
        print("Roll not found.")


def main():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()