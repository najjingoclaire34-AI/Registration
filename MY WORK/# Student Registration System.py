# Student Registration System

class Student:
    def __init__(self, student_id, name, age, course):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course

    def __str__(self):
        return f"ID: {self.student_id}, Name: {self.name}, Age: {self.age}, Course: {self.course}"


class StudentRegistrationSystem:
    def __init__(self):
        self.students = {}

    def add_student(self):
        student_id = input("Enter Student ID: ")
        if student_id in self.students:
            print("Student ID already exists!")
            return
        name = input("Enter Student Name: ")
        age = input("Enter Student Age: ")
        course = input("Enter Student Course: ")
        self.students[student_id] = Student(student_id, name, age, course)
        print("Student added successfully!")

    def remove_student(self):
        student_id = input("Enter Student ID to remove: ")
        if student_id in self.students:
            del self.students[student_id]
            print("Student removed successfully!")
        else:
            print("Student not found!")

    def update_student(self):
        student_id = input("Enter Student ID to update: ")
        if student_id in self.students:
            print("Enter new details (leave blank to keep current value):")
            name = input(f"Name ({self.students[student_id].name}): ") or self.students[student_id].name
            age = input(f"Age ({self.students[student_id].age}): ") or self.students[student_id].age
            course = input(f"Course ({self.students[student_id].course}): ") or self.students[student_id].course
            self.students[student_id] = Student(student_id, name, age, course)
            print("Student updated successfully!")
        else:
            print("Student not found!")

    def display_students(self):
        if not self.students:
            print("No students registered.")
        else:
            print("\nRegistered Students:")
            for student in self.students.values():
                print(student)

    def run(self):
        while True:
            print("\n--- Student Registration System ---")
            print("1. Add Student")
            print("2. Remove Student")
            print("3. Update Student")
            print("4. Display Students")
            print("5. Exit")
            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.remove_student()
            elif choice == "3":
                self.update_student()
            elif choice == "4":
                self.display_students()
            elif choice == "5":
                print("Exiting system... Goodbye!")
                break
            else:
                print("Invalid choice! Please try again.")


if __name__ == "__main__":
    system = StudentRegistrationSystem()
    system.run()
