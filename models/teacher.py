from datetime import datetime
from typing import Optional

class Teacher:
    def __init__(self, first_name: str, last_name: str, email: str, department: str):
        self._id = None
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.department = department
        self.rating = None
        self.hired_at = datetime.now()

    def to_dict(self):
        return {
            "first_name": self.first_name,
            "last_name": self.last_name,
            "email": self.email,
            "department": self.department,
            "rating": self.rating,
            "hired_at": self.hired_at
        }

    def save(self, teachers_collection):
        if self._id:
            teachers_collection.update_one({"_id": self._id}, {"$set": self.to_dict()})
        else:
            result = teachers_collection.insert_one(self.to_dict())
            self._id = result.inserted_id
        return self._id

    @classmethod
    def from_dict(cls, data):
        teacher = cls(
            first_name=data["first_name"],
            last_name=data["last_name"],
            email=data["email"],
            department=data["department"]
        )
        teacher._id = data.get("_id")
        teacher.rating = data.get("rating")
        teacher.hired_at = data.get("hired_at", datetime.now())
        return teacher