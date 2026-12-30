"""This is made to add value to the table """

from database_scripts.database import add_student, initialize_database

initialize_database()

add_student("101", "Aarav", 85)
add_student("102", "Meera", 92)
add_student("103", "Mayank", 56)
add_student("104", "Sham", 78)

print("Student database initialized and sample students added.")