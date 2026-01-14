import pymongo
from pymongo import MongoClient

URI = "mongodb+srv://popovichspgmaster1_db_user:a06FVqGHvSyixsn2@cluster0.hdac0cu.mongodb.net/?appName=Cluster0"

class DatabaseConnection:
    def __init__(self):
        self.client = MongoClient(URI)
        self.db = self.client.education_db
        self.courses = self.db.courses
        self.students = self.db.students
        self.teachers = self.db.teachers