from datetime import datetime
from typing import Optional
from bson import ObjectId

class Course:
    def __init__(self, name: str, description: str, teacher_id: str, duration_hours: int):
        self._id = None
        self.name = name
        self.description = description
        self.teacher_id = teacher_id
        self.duration_hours = duration_hours
        self.student_count = 0
        self.created_at = datetime.now()

    def to_dict(self):
        return {
            "name": self.name,
            "description": self.description,
            "teacher_id": self.teacher_id,
            "duration_hours": self.duration_hours,
            "student_count": self.student_count,
            "created_at": self.created_at
        }

    def save(self, courses_collection):
        if self._id:
            courses_collection.update_one({"_id": self._id}, {"$set": self.to_dict()})
        else:
            result = courses_collection.insert_one(self.to_dict())
            self._id = result.inserted_id
        return self._id

    @classmethod
    def from_dict(cls, data):
        course = cls(
            name=data["name"],
            description=data["description"],
            teacher_id=data["teacher_id"],
            duration_hours=data["duration_hours"]
        )
        course._id = data.get("_id")
        course.student_count = data.get("student_count", 0)
        course.created_at = data.get("created_at", datetime.now())
        return course