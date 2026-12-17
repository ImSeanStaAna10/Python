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






# STUDENT GRADE CALCULATOR / Functions
print("STUDENT GRADE CALCULATOR / Functions")
print()
def calculate_average(prelim, midterm, finals):
  result = (prelim + midterm + finals) / 3
  return result

is_passed = False

while not is_passed:
  prelim = float(input("Enter Prelim Grade:"))
  midterm = float(input("Enter midterm Grade:"))
  finals = float(input("Enter finals Grade:"))

  average = calculate_average(prelim, midterm, finals)
  print(f"Average Grade: {average:.2f}")

  if average >= 75:
    is_passed = True
    print("Status: Passed")
  else:
    print("Status: Failed - Please try again")






# STUDENT INFORMATION SYSTEM / Global and Local Variable
print("STUDENT INFORMATION SYSTEM / Global and Local Variable")

school_name = "Taguig City University"  # Global variable
def display_student():
    student_name = "Sean Sta Ana"  # Local variable

    print(f"Student Name: {student_name}")
    print(f"School Name: {school_name}")

display_student()
print(f"\nSchool Name Outside Function: {school_name}")






