from abc import ABC, abstractmethod
import csv
import os

class Gradeable (ABC):
    @abstractmethod
    def calculate_grade (self):
        pass

    @abstractmethod
    def to_dict (self):
        pass
    
class Student (Gradeable):
    def __init__ (self, name:str, grades:list [float]):
        self.name = name 
        self.grades = grades

    def calculate_grade (self):
        return sum (self.grades) / len (self.grades) if self.grades else 0.0

    def to_dict (self):
        # returns student data as a dictionary
        return {"type": "student", "name": self.name, "grades": ",".join (map (str, self.grades))}

class Course (Gradeable):
    def __init__ (self, name: str, student_grades: dict [str, float]):
        self.name = name 
        self.student_grades = student_grades

    def calculate_grade (self):
        grades = list (self.student_grades.values ())
        return sum (grades) / len (grades) if grades else 0.0

    def to_dict (self):
        # calculates the grade average for the course
        return {"type": "course", "name": self.name, "student_grades": str (self.student_grades)} 