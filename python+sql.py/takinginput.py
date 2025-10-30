import sqlite3

a = sqlite3.connect('Student.db')
b = a.cursor()

b.execute('create table student_details(s_id,s_name,s_age,s_course)')
count=int(input("Enter a student count:"))
for i in range (count):
    s_id = int(input('Enter the student id: '))
    s_name = input('Enter the name: ')
    s_age = int(input('Enter the student age: '))
    s_course = input('Enter the course name: ')

    query = "INSERT INTO Student_details(s_id, s_name, s_age, s_course) VALUES (?, ?, ?, ?)"
    b.execute(query, (s_id, s_name, s_age, s_course))
a.commit()

res = b.execute('SELECT * FROM Student_details')
print(list(res))

a.close()