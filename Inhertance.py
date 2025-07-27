#inheritance or mana - allows a child class to inherit methods and attributes from parent class
# it is used to create a variation of objects
# kung anong kaya gawin ng parent class ay kaya rin gawin ng child class

# parent class - is the class where we inherit all the functions and attributes , they are also called the "base class" or the "super class" in tagalog ninuno.
# child class - are variation of parent class they have same attributes and function but child class can have their own functions and attributes that the parent class doesn't have.

class Person: #PARENT CLASS:
    def __init__(self,firstname,lastname,):
        self.firstName = firstname
        self.lastname = lastname
    def selfIntroduce(self):
        print("Hi I am " + self.firstName + " " + self.lastname)
    def callLastName(self):
        print(self.lastname)

# super() function - can be only used by a child class it pertains to its parent using that function we can access every function in our parent clas inside our child class
# overriding - babaguhin ang purpose ng isang bagay
# child class have the ability to have its own attribute and object functions using overriding Constructor

class student(Person): #CHILD CLASS
    def __init__(self,firstname , lastname , section): #initialized function for child class and then below yung super() keyword we override it
        super().__init__(firstname , lastname) # overriding we use to refer to parent class in order to retain the function of parent class for to still have access even we were going to add some changes in our child class
        self.section = section

    def selfIntroduction(self):# you can have also objectfunction in your child class
        print("Hi I AM " + self.firstName + " " + self.lastname + " from " + self.section)

    def sayHi(self):
        super().selfIntroduce() # customizing overroad objectfunction it refer to retain what the parent class objectfunction can do
        print("I am from section " + self.section)

class teacher(Person): # another CHILD CLASS
    def __init__(self,firstname, lastname , subject):
        super().__init__(firstname, lastname) # refering to the parent class to retain its function in the child class or simply override
        self.subject = subject

    def sayhelloClass(self):
        super().selfIntroduce()
        print("Hello class I am Teaching you " + self.subject )

class employee(Person):
    def __init__(self, firstname , lastname , agency):
        super().__init__(firstname , lastname)
        self.agency = agency

    def sayHiboss(self):
        print("HI BOSS")
        super().selfIntroduce()



#instantiate objects
studentOne = student("sean" , "sta ana", "gashope")
studentTwo = student("karl", "iligan", "gashope")
print()
teacherOne = teacher("jeric" ,"nuez", "mobile programming")
print()
empOne = employee("monkey" , "D. luffy", "strawhat Agency")


#printing function
studentOne.sayHi()
print()
teacherOne.sayhelloClass()
print()
empOne.sayHiboss()

print()
studentOne.callLastName()
studentTwo.callLastName()
teacherOne.callLastName()


# child class have the ability to have its own attribute and object functions using overriding Constructor

