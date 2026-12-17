# Number Classifier / for loop with conditional 
print("NUMBER CLASSIFIER:")
print()
for number in range(1, 11):

    if number == 5:
        continue

    if number % 2 == 0:
        print(f"{number} is even.")
    else:
        print(f"{number} is odd.")
print()


# Student Management Challenge / use list
print("STUDENT MANAGEMENT CHALLENGE:")
print()

students = ["Sean", "Christian", "Shane"]

students.append("Andrei")
students.remove("Christian")
students[2] = "John"

for student in students:
    print(student)

print(f"Total Students: {len(students)}")
print()


# Student information Challenge / tuples
print("STUDENT INFORMATION CHALLENGE:")
print()

student_info = ("Sean" , 22  , "BSCS")
for index in range (len(student_info)):
    print(f"Index: {index}: {student_info[index]}")
print()




 
# Unique Student Name Challenge / sets
print("UNIQUE STUDENT CHALLENGE:") 
print()
group_a = {"Sean", "John", "Karl", "Jane" , "Sheryn"}
group_b = {"Sofia", "Fiona" , "Karl", "Jasmin" , "Jamie"}

print(group_a | group_b)
group_b.add("Earl") # added earl
group_b.remove("Sofia") # removes sofia

total_students = group_a | group_b
print()
print(f"Total number of Unique Studen: {len(total_students)}")

