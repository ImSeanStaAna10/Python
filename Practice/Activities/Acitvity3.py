# STUDENT RECORD MANAGEMENT SYSTEM / Dictionary
print("STUDENT RECORD MANAGEMENT SYSTEM / Dictionary")
print
Student = {
"Name" : "Sean",
"Age" : 22,
"Course" : "Computer Science",
"Year_level" : 4,
}


print(f"Student Name: {Student['Name']}")
print(f"Course: {Student['Course']}")


Student["Age"] = 23
Student["City"] = "Taguig"
Student["Section"] = "4B"

Student.pop("Year_level")

for key, student in Student.items():
  print(f"{key}: {student}")

print(len(Student))


