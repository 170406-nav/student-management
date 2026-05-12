import json

students = []

# Load data from file
def load_data():
    global students
    try:
        with open("students.json", "r") as file:
            students = json.load(file)
    except:
        students = []

# Save data to file
def save_data():
    with open("students.json", "w") as file:
        json.dump(students, file)

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    
    student = {"name": name, "roll": roll}
    students.append(student)
    
    save_data()
    print("Student added successfully!\n")

def view_students():
    if len(students) == 0:
        print("No students found.\n")
    else:
        for s in students:
            print("Name:", s["name"], "| Roll:", s["roll"])
        print()

def search_student():
    roll = input("Enter roll number to search: ")
    
    for s in students:
        if s["roll"] == roll:
            print("Student found:", s["name"], "\n")
            return
    
    print("Student not found.\n")

load_data()

while True:
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")
    
    choice = input("Enter choice: ")
    
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("Exiting program...")
        break
    else:
        print("Invalid choice\n")