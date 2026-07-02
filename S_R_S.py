def Student_Result_System():

    def get_grade(marks):
        if marks >= 90:
            return "A+"
        elif marks >= 80:
            return "A"
        elif marks >= 70:
            return "B"
        elif marks >= 60:
            return "C"
        elif marks >= 50:
            return "D"
        elif marks >= 40:
            return "E"
        else:
            return "F"

    def add_student():
        name = input("Enter name: ")
        marks = int(input("Enter marks: "))

        grade = get_grade(marks)

        file = open("student.info", "a")
        file.write(name + " " + str(marks) + " " + grade + "\n")
        file.close()

        print("Added successfully with grade:", grade)

    def show_student():
        file = open("student.info", "r")

        print("\n--- Student Records ---")
        for line in file:
            print(line.strip())

        file.close()

    def search_student():
        search = input("Enter student name: ")

        file = open("student.info", "r")

        found = False

        for line in file:
            data = line.strip().split()

            if data[0].lower() == search.lower():
                print("Student Found:", line.strip())
                found = True
                break

        file.close()

        if not found:
            print("Student not found!")

    def show_grade():
        file = open("student.info", "r")

        print("\n--- Students with Grades ---")

        for line in file:
            data = line.strip().split()

            name = data[0]
            marks = int(data[1])
            grade = data[2]

            print(name, marks, grade)

        file.close()

    while True:

        print("\n===== Student Result System =====")
        print("1. Add Student")
        print("2. Show Students")
        print("3. Search Student")
        print("4. Show Grades")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            show_student()

        elif choice == "3":
            search_student()

        elif choice == "4":
            Show_Grades()

        elif choice == "5":
            print("Exiting system...")
            break

        else:
            print("Invalid choice")


Student_Result_System()