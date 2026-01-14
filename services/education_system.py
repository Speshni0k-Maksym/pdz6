from datetime import datetime
from bson import ObjectId
from models.teacher import Teacher
from models.courses import Course
from models.student import Student

class EducationSystem:
    def __init__(self, database):
        self.db = database
        self.courses_collection = database.courses
        self.students_collection = database.students
        self.teachers_collection = database.teachers

    def initialize_database(self):
        teachers_data = [
            {"first_name": "John", "last_name": "Smith", "email": "john.smith@university.com", "department": "Computer Science"},
            {"first_name": "Emma", "last_name": "Johnson", "email": "emma.johnson@university.com", "department": "Mathematics"},
            {"first_name": "Michael", "last_name": "Brown", "email": "michael.brown@university.com", "department": "Physics"}
        ]
        
        teachers = []
        for teacher_data in teachers_data:
            teacher = Teacher(**teacher_data)
            teacher_id = teacher.save(self.teachers_collection)
            teacher._id = teacher_id
            teachers.append(teacher)

        courses_data = [
            {"name": "Python Programming", "description": "Introduction to Python", "teacher_id": teachers[0]._id, "duration_hours": 40},
            {"name": "Advanced Algorithms", "description": "Data structures and algorithms", "teacher_id": teachers[0]._id, "duration_hours": 60},
            {"name": "Calculus I", "description": "Differential calculus", "teacher_id": teachers[1]._id, "duration_hours": 45},
            {"name": "Linear Algebra", "description": "Matrix theory", "teacher_id": teachers[1]._id, "duration_hours": 50},
            {"name": "Quantum Mechanics", "description": "Introduction to quantum physics", "teacher_id": teachers[2]._id, "duration_hours": 55}
        ]

        courses = []
        for course_data in courses_data:
            course = Course(**course_data)
            course_id = course.save(self.courses_collection)
            course._id = course_id
            courses.append(course)

        students_data = [
            {"first_name": "Alice", "last_name": "Williams", "email": "alice@student.com", "age": 20, "courses": [courses[0]._id, courses[2]._id]},
            {"first_name": "Bob", "last_name": "Davis", "email": "bob@student.com", "age": 21, "courses": [courses[0]._id, courses[1]._id, courses[3]._id]},
            {"first_name": "Charlie", "last_name": "Miller", "email": "charlie@student.com", "age": 22, "courses": [courses[1]._id, courses[4]._id]},
            {"first_name": "Diana", "last_name": "Wilson", "email": "diana@student.com", "age": 19, "courses": [courses[2]._id, courses[3]._id]},
            {"first_name": "Edward", "last_name": "Moore", "email": "edward@student.com", "age": 20, "courses": [courses[0]._id, courses[4]._id]}
        ]

        for student_data in students_data:
            student = Student(
                first_name=student_data["first_name"],
                last_name=student_data["last_name"],
                email=student_data["email"],
                age=student_data["age"]
            )
            for course_id in student_data["courses"]:
                student.add_course(course_id)
            student.save(self.students_collection)

        for course in courses:
            self.update_course_student_count(course._id)

    def update_course_student_count(self, course_id):
        count = self.students_collection.count_documents({"courses": course_id})
        self.courses_collection.update_one({"_id": course_id}, {"$set": {"student_count": count}})

    def add_student(self):
        print("\n--- Add New Student ---")
        first_name = input("First name: ")
        last_name = input("Last name: ")
        email = input("Email: ")
        age = int(input("Age: "))
        
        student = Student(first_name, last_name, email, age)
        
        print("\nAvailable courses:")
        courses = list(self.courses_collection.find({}, {"name": 1}))
        for course in courses:
            print(f"{course['_id']}: {course['name']}")
        
        while True:
            course_id = input("\nEnter course ID to enroll (or 'done' to finish): ")
            if course_id.lower() == 'done':
                break
            try:
                course_id_obj = ObjectId(course_id)
                if self.courses_collection.find_one({"_id": course_id_obj}):
                    student.add_course(course_id_obj)
                    self.update_course_student_count(course_id_obj)
                else:
                    print("Course not found")
            except:
                print("Invalid course ID")
        
        student.save(self.students_collection)
        print(f"Student {first_name} {last_name} added successfully!")

    def view_all_courses(self):
        print("\n--- All Courses ---")
        courses = list(self.courses_collection.find())
        
        for course in courses:
            teacher = self.teachers_collection.find_one({"_id": course["teacher_id"]})
            teacher_name = f"{teacher['first_name']} {teacher['last_name']}" if teacher else "Unknown"
            
            print(f"\nID: {course['_id']}")
            print(f"Name: {course['name']}")
            print(f"Description: {course['description']}")
            print(f"Teacher: {teacher_name}")
            print(f"Duration: {course['duration_hours']} hours")
            print(f"Students enrolled: {course.get('student_count', 0)}")

    def find_students_on_course(self):
        print("\n--- Find Students on Course ---")
        course_id = input("Enter course ID: ")
        
        try:
            course_id_obj = ObjectId(course_id)
            course = self.courses_collection.find_one({"_id": course_id_obj})
            
            if not course:
                print("Course not found")
                return
            
            print(f"\nStudents enrolled in '{course['name']}':")
            students = list(self.students_collection.find({"courses": course_id_obj}))
            
            if not students:
                print("No students enrolled in this course")
                return
            
            for student in students:
                print(f"- {student['first_name']} {student['last_name']} ({student['email']})")
                
        except:
            print("Invalid course ID")

    def update_teacher_data(self):
        print("\n--- Update Teacher Data ---")
        teacher_id = input("Enter teacher ID: ")
        
        try:
            teacher_id_obj = ObjectId(teacher_id)
            teacher = self.teachers_collection.find_one({"_id": teacher_id_obj})
            
            if not teacher:
                print("Teacher not found")
                return
            
            print(f"\nCurrent data for {teacher['first_name']} {teacher['last_name']}:")
            print(f"Email: {teacher['email']}")
            print(f"Department: {teacher['department']}")
            print(f"Rating: {teacher.get('rating', 'Not set')}")
            
            print("\nWhat would you like to update?")
            print("1. Update rating")
            print("2. Update email")
            print("3. Update department")
            
            choice = input("Enter choice (1-3): ")
            
            if choice == "1":
                rating = float(input("Enter new rating (0-10): "))
                self.teachers_collection.update_one(
                    {"_id": teacher_id_obj},
                    {"$set": {"rating": rating}}
                )
                print("Rating updated successfully!")
                
            elif choice == "2":
                email = input("Enter new email: ")
                self.teachers_collection.update_one(
                    {"_id": teacher_id_obj},
                    {"$set": {"email": email}}
                )
                print("Email updated successfully!")
                
            elif choice == "3":
                department = input("Enter new department: ")
                self.teachers_collection.update_one(
                    {"_id": teacher_id_obj},
                    {"$set": {"department": department}}
                )
                print("Department updated successfully!")
                
        except:
            print("Invalid teacher ID")

    def delete_course(self):
        print("\n--- Delete Course ---")
        course_id = input("Enter course ID: ")
        
        try:
            course_id_obj = ObjectId(course_id)
            course = self.courses_collection.find_one({"_id": course_id_obj})
            
            if not course:
                print("Course not found")
                return
            
            student_count = self.students_collection.count_documents({"courses": course_id_obj})
            
            if student_count > 0:
                print(f"Cannot delete course. {student_count} students are enrolled.")
                return
            
            self.courses_collection.delete_one({"_id": course_id_obj})
            print(f"Course '{course['name']}' deleted successfully!")
            
        except:
            print("Invalid course ID")

    def show_course_statistics(self):
        print("\n--- Course Statistics ---")
        
        pipeline = [
            {
                "$lookup": {
                    "from": "students",
                    "localField": "_id",
                    "foreignField": "courses",
                    "as": "enrolled_students"
                }
            },
            {
                "$project": {
                    "name": 1,
                    "total_students": {"$size": "$enrolled_students"},
                    "average_age": {"$avg": "$enrolled_students.age"}
                }
            }
        ]
        
        stats = list(self.courses_collection.aggregate(pipeline))
        
        for stat in stats:
            print(f"\nCourse: {stat['name']}")
            print(f"Total students: {stat['total_students']}")
            if stat['average_age']:
                print(f"Average student age: {stat['average_age']:.1f}")
            else:
                print("Average student age: N/A")

    def find_courses_by_teacher(self, teacher_id):
        courses = list(self.courses_collection.find({"teacher_id": ObjectId(teacher_id)}))
        return courses

    def update_course_name(self, course_id, new_name):
        result = self.courses_collection.update_one(
            {"_id": ObjectId(course_id)},
            {"$set": {"name": new_name}}
        )
        return result.modified_count > 0

    def menu(self):
        while True:
            print("\n=== Education System Menu ===")
            print("1. Add Student")
            print("2. View All Courses")
            print("3. Find Students on Course")
            print("4. Update Teacher Data")
            print("5. Delete Course")
            print("6. Show Course Statistics")
            print("7. Exit")
            
            choice = input("\nEnter your choice (1-7): ")
            
            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.view_all_courses()
            elif choice == "3":
                self.find_students_on_course()
            elif choice == "4":
                self.update_teacher_data()
            elif choice == "5":
                self.delete_course()
            elif choice == "6":
                self.show_course_statistics()
            elif choice == "7":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")