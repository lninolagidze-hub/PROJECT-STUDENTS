class Student:
    def __init__(self, list_number, name, grade):
        self.list_number = list_number
        self.name = name
        self.grade = grade


class StudentSystem:
    def __init__(self):
        self.students = []
        self.next_number = 1  # ავტომატური list number

    # 1. დამატება სტუდენტის
    def add_student(self):
        name = input("შეიყვანეთ სტუდენტის სახელი: ")

        while True:
            grade = input("შეიყვანეთ შეფასება (A / B / C): ").upper()
            if grade in ["A", "B", "C"]:
                break
            else:
                print("შეცდომა! მხოლოდ A, B ან C")

        student = Student(self.next_number, name, grade)
        self.students.append(student)
        print(f"დამატებულია სტუდენტი #{self.next_number}")

        self.next_number += 1

    # 2. რომ ვნახო ყველა, ვინც ყავს სიაში
    def show_students(self):
        if not self.students:
            print("სტუდენტები არ არსებობს")
            return

        print("\n--- სტუდენტების სია ---")
        for s in self.students:
            print(f"#{s.list_number} | {s.name} | {s.grade}")

    # 3. სიის ნომრით ორმ მოვნახო
    def search_student(self):
        try:
            num = int(input("შეიყვანეთ list number: "))
        except ValueError:
            print("არასწორი რიცხვი!")
            return

        for s in self.students:
            if s.list_number == num:
                print(f"მოიძებნა: #{s.list_number} | {s.name} | {s.grade}")
                return

        print("სტუდენტი ვერ მოიძებნა")

    # 4. შეფასება რომ განვაახლო
    def update_grade(self):
        try:
            num = int(input("რომელი სტუდენტის ნომერი გსურთ (list number): "))
        except ValueError:
            print("არასწორი რიცხვი!")
            return

        for s in self.students:
            if s.list_number == num:
                while True:
                    new_grade = input("ახალი შეფასება (A / B / C): ").upper()
                    if new_grade in ["A", "B", "C"]:
                        s.grade = new_grade
                        print("შეფასება განახლდა!")
                        return
                    else:
                        print("მხოლოდ A / B / C")
        print("სტუდენტი ვერ მოიძებნა")

    # Menu
    def run(self):
        while True:
            print("\n===== STUDENT SYSTEM =====")
            print("1. ახალი სტუდენტის დამატება")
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
                print("დასრულდა პროგრამა")
                break
            else:
                print("არასწორი არჩევანი!")


# გაშვება
app = StudentSystem()
app.run()
