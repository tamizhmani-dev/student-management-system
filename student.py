# 🎓 Student Management System in Python

# Empty list to store student records
students = []

# Function to add a student
def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    marks = input("Enter marks: ")
    students.append({"name": name, "roll": roll, "marks": marks})
    print("✅ Student added successfully!\n")

# Function to display all students
def display_students():
    if not students:
        print("❌ No student records found.\n")
        return
    print("\n--- Student Details ---")
    for s in students:
        print(f"Name: {s['name']}, Roll No: {s['roll']}, Marks: {s['marks']}")
    print()

# Function to update student details
def update_student():
    roll = input("Enter roll number to update: ")
    for s in students:
        if s['roll'] == roll:
            s['name'] = input("Enter new name: ")
            s['marks'] = input("Enter new marks: ")
            print("✅ Student record updated successfully!\n")
            return
    print("❌ Student not found.\n")

# Function to delete student record
def delete_student():
    roll = input("Enter roll number to delete: ")
    for s in students:
        if s['roll'] == roll:
            students.remove(s)
            print("✅ Student record deleted successfully!\n")
            return
    print("❌ Student not found.\n")

# Main menu
def main():
    while True:
        print("=== Student Management System ===")
        print("1.   Student")
        print("2. Display Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")
        choice = input("Enter your choice (1–5): ")

        if choice == '1':
            add_student()
        elif choice == '2':
            display_students()
        elif choice == '3':
            update_student()
        elif choice == '4':
            delete_student()
        elif choice == '5':
            print("👋 Exiting... Thank you!")
            break
        else:
            print("⚠️ Invalid choice. Try again.\n")

# Run the program
if __name__ == "__main__":
    main()
