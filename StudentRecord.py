import csv
filepath = r"C:\StudentRecord\StudentRecord.csv"
def write_file():
    with open(filepath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["S.No", "Name", "Marks", "Grade"])
        writer.writerow(["1", "Arsath", "85%", "A"])
        writer.writerow(["2", "Ram", "70%", "B"])
    print("File created!")
def read_file():
    with open(filepath, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            print(row)
def add_student():
    sno = input("S.No: ")
    name = input("Name: ")
    marks = input("Marks: ")
    grade = input("Grade: ")

    with open(filepath, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([sno, name, marks, grade])
    print("Student added!")
def delete_student():
    name = input("Enter name to delete: ")
    rows = []

    with open(filepath, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[1] != name:
                rows.append(row)

    with open(filepath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    print("Deleted!")
def search_student():
    name = input("Enter name to search: ")
    with open(filepath, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[1] == name:
                print("Found:", row)
                return
    print("Not found!")
def update_student():
    name = input("Enter name to update: ")
    rows = []
    with open(filepath, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[1] == name:
                print("Enter new details:")
                row[2] = input("New Marks: ")
                row[3] = input("New Grade: ")
            rows.append(row)
    with open(filepath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)
    print("Updated!")
def menu():
    print("\n1.Write 2.Read 3.Add 4.Delete 5.Search 6.Update 7.Exit")
    ch = input("Choice: ")

    if ch == '1':
        write_file()
        menu()
    elif ch == '2':
        read_file()
        menu()
    elif ch == '3':
        add_student()
        menu()
    elif ch == '4':
        delete_student()
        menu()
    elif ch == '5':
        search_student()
        menu()
    elif ch == '6':
        update_student()
        menu()
    elif ch == '7':
        print("Bye")
    else:
        print("Wrong choice")
        menu()

menu()