from datetime import datetime
from typing import List
from bson import ObjectId

class Student:
    def __init__(self, first_name: str, last_name: str, email: str, age: int):
        self._id = None
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.age = age
        self.courses = []
        self.attendance_history = []
        self.enrolled_at = datetime.now()

    def to_dict(self):
        return {
            "first_name": self.first_name,
            "last_name": self.last_name,
            "email": self.email,
            "age": self.age,
            "courses": self.courses,
            "attendance_history": self.attendance_history,
            "enrolled_at": self.enrolled_at
        }

    def add_course(self, course_id: str):
        if course_id not in self.courses:
            self.courses.append(course_id)
            self.add_attendance_record(course_id, "enrolled")

    def add_attendance_record(self, course_id: str, action: str):
        record = {
            "course_id": course_id,
            "action": action,
            "date": datetime.now()
        }
        self.attendance_history.append(record)

    def save(self, students_collection):
        if self._id:
            students_collection.update_one({"_id": self._id}, {"$set": self.to_dict()})
        else:
            result = students_collection.insert_one(self.to_dict())
            self._id = result.inserted_id
        return self._id

    @classmethod
    def from_dict(cls, data):
        student = cls(
            first_name=data["first_name"],
            last_name=data["last_name"],
            email=data["email"],
            age=data["age"]
        )
        student._id = data.get("_id")
        student.courses = data.get("courses", [])
        student.attendance_history = data.get("attendance_history", [])
        student.enrolled_at = data.get("enrolled_at", datetime.now())
        return student