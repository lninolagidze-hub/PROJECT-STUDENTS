class Student:
    def __init__(self, name, grade):
        try:
            with open("students.txt", "r") as file:
                lines = file.readlines()

                if lines:
                    self.list_number = int(lines[-1].split(",")[0]) + 1
                else:
                    self.list_number = 1

        except FileNotFoundError:
            self.list_number = 1

        self.name = name
        self.grade = grade


class StudentSystem:
    def add_student(self):
        name = input("შეიყვანეთ სტუდენტის სახელი: ")

        while True:
            grade = input("შეიყვანეთ შეფასება (A, B ან C): ").upper()

            if grade in ["A", "B", "C"]:
                break

            print("მხოლოდ A, B ან C!")

        student = Student(name, grade)

        with open("students.txt", "a") as file:
            file.write(
                f"{student.list_number},{student.name},{student.grade}\n"
            )

        print("სტუდენტი დაემატა.")

    def show_students(self):
        try:
            with open("students.txt", "r") as file:
                lines = file.readlines()

                if not lines:
                    print("სტუდენტები არ არიან დამატებული.")
                    return

                for line in lines:
                    number, name, grade = line.strip().split(",")

                    print(
                        f"ნომერი: {number}, "
                        f"სახელი: {name}, "
                        f"შეფასება: {grade}"
                    )

        except FileNotFoundError:
            print("სტუდენტები არ არიან დამატებული.")

    def search_student(self):
        number = input("შეიყვანეთ სტუდენტის ნომერი: ")

        try:
            with open("students.txt", "r") as file:
                for line in file:
                    num, name, grade = line.strip().split(",")

                    if num == number:
                        print(
                            f"ნომერი: {num}, "
                            f"სახელი: {name}, "
                            f"შეფასება: {grade}"
                        )
                        return

            print("სტუდენტი ვერ მოიძებნა.")

        except FileNotFoundError:
            print("სტუდენტები არ არიან დამატებული.")

    def update_grade(self):
        number = input("შეიყვანეთ სტუდენტის ნომერი: ")

        try:
            with open("students.txt", "r") as file:
                lines = file.readlines()

            found = False

            with open("students.txt", "w") as file:
                for line in lines:
                    num, name, grade = line.strip().split(",")

                    if num == number:
                        found = True

                        while True:
                            new_grade = input(
                                "ახალი შეფასება (A, B ან C): "
                            ).upper()

                            if new_grade in ["A", "B", "C"]:
                                break

                            print("მხოლოდ A, B ან C!")

                        file.write(f"{num},{name},{new_grade}\n")

                    else:
                        file.write(line)

            if found:
                print("შეფასება განახლდა.")
            else:
                print("სტუდენტი ვერ მოიძებნა.")

        except FileNotFoundError:
            print("სტუდენტები არ არიან დამატებული.")

    def run(self):
        while True:
            print("\n1. სტუდენტის დამატება")
            print("2. ყველა სტუდენტის ნახვა")
            print("3. სტუდენტის მოძებნა ნომრით")
            print("4. შეფასების განახლება")
            print("5. გასვლა")

            choice = input("აირჩიეთ: ")

            if choice == "1":
                self.add_student()

            elif choice == "2":
                self.show_students()

            elif choice == "3":
                self.search_student()

            elif choice == "4":
                self.update_grade()

            elif choice == "5":
                print("პროგრამა დასრულდა.")
                break

            else:
                print("არასწორი არჩევანი!")


system = StudentSystem()
system.run()
