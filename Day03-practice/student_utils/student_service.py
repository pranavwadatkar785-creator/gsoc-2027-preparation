import json
from student_utils.models import Student

def invalid_age() -> int:
    while True:
        try:
            age = int(input("Enter Age: "))
            if 0 <= age <= 100:
                return age
            else:
                print("Invalid age. Enter age between 0 and 100.")

        except ValueError:
            print("Please enter a valid integer.")

    
def add_student():
    name = input("Enter Name: ")
    age = invalid_age()
    marks = float(input("Enter Marks"))

    obj = Student(name, age, marks)
    students = get_all_students()
    students.append(obj.to_dict())
    
    with open("student.json", "w", encoding="utf-8") as file:
        json.dump(students,file,indent= 4)
        return "Student Added."

def get_all_students():
    try:
        with open("student.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []