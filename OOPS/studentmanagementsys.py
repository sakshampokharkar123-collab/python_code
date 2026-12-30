class Student:

    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
        print("************************")


class StudentManagementSystem:

    def __init__(self):
        self.studentsList = []

    def add_student(self, name, roll_no, marks):
        student = Student(name, roll_no, marks)
        self.studentsList.append(student)
        return True

    def display_students(self):

        if not self.studentsList:
            print("No student records found.")
            return

        print("\nStudent Records:")
        for student in self.studentsList:
            student.display()

    def search_student(self, roll_no):

        for student in self.studentsList:
            if student.roll_no == roll_no:
                print("\nStudent Found:")
                student.display()
                return True

        print("Student not found.")
        return False

    def delete_student(self, roll_no):

        for student in self.studentsList:
            if student.roll_no == roll_no:
                self.studentsList.remove(student)
                print("Student deleted successfully.")
                return True

        print("Student not found.")
        return False


sms = StudentManagementSystem()

while True:

    print("STUDENT MANAGEMENT SYSTEM")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        name = input("Enter student name: ")
        roll_no = input("Enter roll number: ")
        marks = float(input("Enter marks: "))

        sms.add_student(name, roll_no, marks)
        print("Student added successfully.")

    elif choice == "2":

        sms.display_students()

    elif choice == "3":

        roll_no = input("Enter roll number to search: ")
        sms.search_student(roll_no)

    elif choice == "4":

        roll_no = input("Enter roll number to delete: ")
        sms.delete_student(roll_no)

    elif choice == "5":

        print("Thank you!")
        break

    else:
        print("Invalid choice. Please try again.")

