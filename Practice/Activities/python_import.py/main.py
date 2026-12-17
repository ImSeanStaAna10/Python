import student
print()
name =  input("Enter Student Name: ")
course =  input("Enter Student Course: ")

print()
prelim =  int(input("Enter prelim: "))
midterm =  int(input("Enter midterm: "))
final = int(input("Enter finals: "))


avg = student.display_student(name , course)
student.get_student_status(prelim ,  midterm , final)
print(f"Average: {avg}")