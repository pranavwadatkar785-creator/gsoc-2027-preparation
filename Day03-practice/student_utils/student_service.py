import json
from student_utils.models import Student
import logging

logger = logging.getLogger(__name__)

def invalid_age() -> int:
    while True:
        try:
            age = int(input("Enter Age: "))
            if 0 <= age <= 100:
                logger.info("Valid age input")
                return age
            else:
                logger.error("Invalid age input")
                print("Invalid age. Enter age between 0 and 100.")

        except ValueError:
            logger.error("Invalid age input")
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
        logger.info("Student saved to file")
        return "Student Added."

def get_all_students():
    try:
        with open("student.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        logger.info("No student file found. Starting fresh.")
        return []
    except json.JSONDecodeError:
        logger.error("Student JSON file is empty or corrupted")
        return []