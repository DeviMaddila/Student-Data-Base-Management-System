
class Student:

    def __init__(self, name, rollno, m1, m2):
        self.name = name
        self.rollno = rollno
        self.m1 = m1
        self.m2 = m2

    def display_student_details(self):
        print("Name:", self.name)
        print("Roll Number:", self.rollno)
        print("Subject 1 Marks:", self.m1)
        print("Subject 2 Marks:", self.m2)
        print("Total Marks:", self.m1 + self.m2)


class StudentManagementSystem:

    def __init__(self):
        self.students = []

    # Method 1: Accept Student Details
    def accept_student_details(self):

        name = input("Enter Student Name: ")
        rollno = int(input("Enter Roll Number: "))

        for student in self.students:
            if student.rollno == rollno:
                print("Roll Number Already Exists!")
                return

        m1 = int(input("Enter Subject 1 Marks: "))
        m2 = int(input("Enter Subject 2 Marks: "))

        student = Student(name, rollno, m1, m2)
        self.students.append(student)

        print("Student Added Successfully!")

    # Method 2: Display Student Details
    def display_all_students(self):

        if len(self.students) == 0:
            print("No Student Records Found!")
            return

        for student in self.students:
            print("\n----------------------")
            student.display_student_details()

    # Method 3: Search Student
    def search_student(self):

        rollno = int(input("Enter Roll Number to Search: "))

        for student in self.students:
            if student.rollno == rollno:
                print("Student Found!")
                student.display_student_details()
                return

        print("Student Not Found!")

    # Method 4: Delete Student
    def delete_student_record(self):

        rollno = int(input("Enter Roll Number to Delete: "))

        for student in self.students:
            if student.rollno == rollno:
                self.students.remove(student)
                print("Student Record Deleted Successfully!")
                return

        print("Student Not Found!")

    # Method 5: Update Student
    def update_student_record(self):

        rollno = int(input("Enter Roll Number to Update: "))

        for student in self.students:
            if student.rollno == rollno:

                print("1. Update Name")
                print("2. Update Subject 1 Marks")
                print("3. Update Subject 2 Marks")
                print("4. Update All Details")

                choice = input("Enter Your Choice: ")

                if choice == "1":
                    student.name = input("Enter New Name: ")

                elif choice == "2":
                    student.m1 = int(input("Enter New Marks: "))

                elif choice == "3":
                    student.m2 = int(input("Enter New Marks: "))

                elif choice == "4":
                    student.name = input("Enter New Name: ")
                    student.m1 = int(input("Enter New Subject 1 Marks: "))
                    student.m2 = int(input("Enter New Subject 2 Marks: "))

                else:
                    print("Invalid Choice!")
                    return

                print("Student Record Updated Successfully!")
                return

        print("Student Not Found!")

    # Method 6: Menu Operations
    def menu(self):

        while True:

            print("\n===== STUDENT DATA MANAGEMENT SYSTEM =====")
            print("1. Add Student")
            print("2. Display All Students")
            print("3. Search Student")
            print("4. Delete Student")
            print("5. Update Student")
            print("6. Exit")

            choice = input("Enter Your Choice: ")

            if choice == "1":
                self.accept_student_details()

            elif choice == "2":
                self.display_all_students()

            elif choice == "3":
                self.search_student()

            elif choice == "4":
                self.delete_student_record()

            elif choice == "5":
                self.update_student_record()

            elif choice == "6":
                print("Thank You! Program Exited.")
                break

            else:
                print("Invalid Choice! Try Again!")


# Main Program
system = StudentManagementSystem()
system.menu()
