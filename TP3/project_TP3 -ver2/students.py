from datetime import date, datetime
import random

class Student:

 def __init__(self, ID, year, month, day, grade1, grade2, grade3):
  self.ID = ID
  self.birthdate = date(year, month, day)
  self.age = datetime.today().year - self.birthdate.year
  self.grades = [grade1, grade2, grade3]
  self.average = (grade1 + grade2 + grade3) / 3


def generate():
  students = []

  for i in range(1, 11):
    ID = i

    year = random.randint(2005, 2008)
    month = random.randint(1, 12)
    day = random.randint(1, 31) 

    grade1 = random.randint(0, 20)
    grade2 = random.randint(0, 20)
    grade3 = random.randint(0, 20)

    student = Student(ID, year, month, day, grade1, grade2, grade3)
    students.append(student)

  return students


