from datetime import date, datetime

class Student:

 def __init__(self, ID, year, month, day, grade1, grade2, grade3):
  self.ID = ID
  self.birthdate = date(year, month, day)
  self.age = datetime.today().year - self.birthdate.year
  self.grades = [grade1, grade2, grade3]
  self.average = (grade1 + grade2 + grade3) / 3


students = [
    Student(232331199118, 2005, 9, 10, 12, 10, 14),
    Student(232331199223, 2000, 1, 11, 13, 2, 20),
    Student(232331199765, 2001, 2, 12, 16, 3, 11),
    Student(232331199094, 2002, 3, 13, 20, 7, 2),
    Student(232331199233, 2003, 4, 14, 1, 15, 16),
    Student(232331199781, 2004, 5, 15, 9, 3, 11),
    Student(232331199000, 2005, 6, 16, 14, 7, 4),
    Student(232331199111, 2006, 7, 17, 18, 5, 14),
    Student(232331199222, 2005, 8, 18, 4, 3, 12),
    Student(232331199333, 2004, 9, 19, 3, 12, 14)
]
