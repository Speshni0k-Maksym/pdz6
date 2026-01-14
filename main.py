from database.connection import DatabaseConnection
from services.education_system import EducationSystem

def main():
    db_connection = DatabaseConnection()
    system = EducationSystem(db_connection.db)
    
    print("Initializing database with sample data...")
    system.initialize_database()
    print("Database initialized successfully!")
    
    system.menu()

main()