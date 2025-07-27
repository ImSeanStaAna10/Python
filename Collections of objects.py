#collection of object
from random import choice


class Person:
    def __init__(self,name):
        self.name = name

    def introduce(self):
        print("I am "+ self.name )

#STORING OBJECT IN A COLLECTION
#using loop to read collections
#using loop to write in collection

listOfPeople = []

for i in range(3):
    pangalan = input("ENTER NAME :")
    tao = Person(pangalan)
    listOfPeople.append(tao)
print(listOfPeople)
for tao in listOfPeople:
    tao.introduce()

print()

#student information authentication


class student:
    def __init__(self, name, course, year, section ):
        self.name = name
        self.course = course
        self. year = year
        self. section = section

    def introduce(self):
        print("Name : " + self.name)
        print("Course : " + self.course)
        print("Year : " + str(self.year))
        print("Section : " + self.section)

#create an empty collection storage , this is where we put the values that we will passed on our constructor
listOfStudents = []
#created a loop so that we can input how much we want until certain condition
while True:
    print()
    name = input("NAME : ")
    course = input("COURSE : ")
    year = int(input("YEAR : "))
    section = input("SECTION : ")

    #create object this arguments will be passsed to our constructor
    person = student(name , course, year, section)
    listOfStudents.append(person)
    print()

    choice = input("create another student? ")
    if choice == "yes": pass
    else: break

#for loop to iterate values inside our collection
i = 0
for person in listOfStudents:
    print("Student # " + str(i))
    print()
    person.introduce()
    i =  i + 1



