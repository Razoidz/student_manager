
class Student:
    def __init__(self,name,age,grade):
        if name != "":
            self.name = name
        else:
            raise ValueError("Name cannot be empty")
        if age > 0:
            self.age = age
        else:
            raise ValueError(f"Age must be greater than 0")
        if grade in ["A","B","C","D","E","F"]:
            self.grade = grade
        else:
            raise ValueError("Invalid grade")


    def get_info(self):
        print(f"{self.name}: {self.age} : {self.grade}")
    def change_grade(self,grade):
        if grade in ["A","B","C","D","E","F"]:
            self.grade = grade
        else:
            print("Enter either A, B, C, D, E or F")

class StudentManager:
    def __init__(self):
        self.students = []
    def add_student(self, name, age, grade):
        
        student = self.find_student(name)
        if student:
            print("Student already on list")
        else:
            new_student = Student(name,age,grade)
            self.students.append(new_student)
                
    def list_students(self):
        if not self.students:
            print("List is empty")
        else:
            for student in self.students:
                print(student.get_info())
    def find_student(self, name):
        for student in self.students:
            if student.name == name:
                return student
        return None
    def update_grade(self, name, new_grade):
        student = self.find_student(name)
        if student:
            student.change_grade(new_grade)
        else:
            print("Student not found")  
    def delete_student(self,name):
        student = self.find_student(name)
        if student:
            self.students.remove(student)
        else:
            print("Student not found")
    def menu(self):
        while True:
                print("===== STUDENT MANAGER =====")
                print("1. Add student")
                print("2. View students")
                print("3. Search student")
                print("4. Update grade")
                print("5. Delete student")
                print("6. Exit")
                menu_input = input("Enter your choice: ")
                if menu_input == "1":
                    try:
                        name = input("Enter student name: ")
                        age = int(input("Enter student age: "))
                        grade = input("Enter student grade: ")
                        self.add_student(name,age,grade)
                    except ValueError as error:
                        print(error)
                    
                elif menu_input == "2":
                    self.list_students()
                elif menu_input == "3":
                    name = input("Enter student name: ")
                    found_name = self.find_student(name)
                    if found_name:
                        found_name.get_info()
                    else:
                        print("Student not found")
                    
                elif menu_input == "4":
                    try:
                        name = input("Enter student name: ")
                        new_grade = input("Enter new student grade: ")
                        self.update_grade(name,new_grade)
                    except ValueError as error:
                        print(error)
                   
                elif menu_input == "5":
                    name = input("Enter student name: ")
                    self.delete_student(name)
                elif menu_input == "6":
                    break
                else:
                    print("Invalid selection")
            
            
            



manager = StudentManager()
manager.menu()