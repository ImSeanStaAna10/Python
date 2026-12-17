
# Simple student eligibility checker.
# Data: student age, name, enrollment status, minimum age
print("STUDENT ELIGIBILITY CHECKER")    
print()
minimum_age = 18
is_registered = False

while not is_registered:
    name_input = input("Enter your name: ").strip()
    age_input = int(input("Enter your age: "))
    enrollment_status_input = input("Are you enrolled? (yes/no): ").strip().lower()

    if age_input < minimum_age:
        print(f"{name_input}, you are not eligible to register yet. Try again.\n")
    elif enrollment_status_input == "yes":
        print(f"{name_input}, you are eligible to register and vote.")
        is_registered = True
    elif enrollment_status_input == "no":
        print(f"{name_input}, you are eligible to register but not to vote.")
        is_registered = True
    else:
        print("Invalid enrollment status. Please enter 'yes' or 'no'.\n")


print("Registration process completed.")
print()




# Student Average Grade Calculator
print("STUDENT AVERAGE GRADE CALCULATOR")
print()
while True:
    continue_input = input("Do you want to calculate a student's average grade? (yes/no): ").strip().lower()
    if continue_input != "yes":
        break
    
    student_name = input("\nEnter student name (or 'exit'): ")

    if student_name.lower() == "exit":
        break

    prelim_grade = float(input("Enter preliminary grade: "))
    final_grade = float(input("Enter final grade: "))

    average_grade = (prelim_grade + final_grade) / 2

    if average_grade >= 75:
        print(f"{student_name} PASSED: {average_grade:.2f}")
    else:
        print(f"{student_name} FAILED: {average_grade:.2f}")

print("Grade calculation completed.")