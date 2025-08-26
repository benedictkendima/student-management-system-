'''
PSEUDOCODE

START
    CREATING VARAIBLE
        variable that stores all student detials
        all students will be stored in a dictionary
    CREATE A FUNCTION TO ADD STUDENTS
        call the key of dictionary to add a new value
        or use update as an inbuild function
    CREATE A FUNCTION FOR DELETE
        name the function
        to delete a key or value use the funtion delete
    CREATE A FUNTION TO UPDATE
        to update to a dictionary, use the key-value pair and add the update function
    CREATE A FUNCTION TO GET STUDENTS DETAILS
        create an variable that will collect your input
        use input to get the key of students
    CREATE A FUNCTION TO DISPLAY STUDENTS
        use print to get students full dictionary
STOP
'''
students_db = {}


def start():
    while True:
        print("""
        1. add student record
        2. delete student record
        3. update student record
        4. get student record
        5. display all student record
        6. seach student
        7. count number of students
        8. filter student by age
        """)
        enter = int(input(""))
        if enter == 1:
            add_student()
            print("i am back to the start function")
        elif enter == 2:
            delete_student()
        elif enter == 3:
            update_student()
        elif enter == 4:
            get_student()
        elif enter == 5:
            display_student()
        elif enter == 6:
            search_student()
        elif enter == 7:
            count_student()
        elif enter == 8:
            filter_by_age()

def add_student():
    print("am exicuting add student")
    name = input("student name ")
    age = int(input("student age "))
    depart = input("student department ")
    key = len(students_db) +1
    students_db[key] = {"name": name, "age": age, "dept": depart}
    print(students_db)

def delete_student():
    student_id = int(input("student id to delete "))
    if student_id in students_db:
        del students_db[student_id]
        print(f"student with id {student_id} deleted successful")
    else:
        print("id not found")

def update_student():
    student_id = int(input("enter id "))
    if student_id in students_db:
        key = input('''
                        name
                        age
                        dept
                    ''')
        if key == "name":
            new_name = input("enter new name ")
            students_db[student_id][key] = new_name
        elif key == "age":
            new_age = input("enter new age ")
            students_db[student_id][key] = new_age
        elif key == "dept":
            new_dept = input("enter new dept ")
            students_db[student_id][key] = new_dept
        print(students_db)
    else:
        print("invalid id")

def display_student():
    for student in students_db:
        print(student)

def get_student():
    student_id = int(input("enter id "))
    if student_id in students_db:
        for student in students_db:
            print(students_db[student])

def search_student():
    search = input("enter student ")
    for search in students_db:
        if search in students_db:
            print(students_db[search])
            break

def count_student():
#    for i in students_db:
    print(len(students_db))

def filter_by_age():
    filter_age = int(input("enter minimum age "))
    for student in students_db:
        if student > filter_age:
            print(students_db[student])

start()
