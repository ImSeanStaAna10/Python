# Object Functions - function declared inside an object
# Object Function represent the objects purpose
# init function is used in constructors
class Animal:
    def __init__(self, type, voice):
        self.type = type
        self.voice = voice

    def action(self): # purpose or something that our object can do
     print(self.voice)

    def IntroduceSelf(self):
        print("I am a " + self.type)

#istantiate object
aOne = Animal("Cat", "meow") # object 1
aOne.IntroduceSelf()
print("And im goes")
aOne.action()
print()
aTwo = Animal("Dog", "Arf") # object 2
aTwo.IntroduceSelf()
print("And im goes")
aTwo.action()

print()

class Vehicle: # create a class or blueprint using constructor
    def __init__(self, type , model , color , location): #initialized function
        self.type = type
        self.model = model
        self.color = color
        self.location = location

    def carLocation(self): #purpose of our object or someting that our object can do
        print(self.location)

    def message(self):
        print("hello passenger i am in, "+ self.location +" with a car type "  + self.type + " and model" + self.model )

motorOne = Vehicle("honda click" , "2022", "black" , "Sta Ana,Taguig") # initializing or creating object

print("WELCOME TO MOVE IT MC TAXI SERVICES")
print()
print("this is your booking info :")
print()
motorOne.message() #calling or function for it to displau

print()

#CHALLENGE / USER IN SOCIAL MEDIA

class SocMedUser: # create a class or blueprint constructor
    def __init__(self, firstname , lastname , likescount , friendslist): # make a function that asl for the paramters
        self.firstname = firstname
        self.lastname = lastname
        self.likescount = likescount
        self.friendslist = friendslist
    def introduction(self): # function that has purpose and object can do
        print("hi my name is " + self.firstname +" "+ self.lastname)

    def fullInfo(self): # function that has purpose and object can do
        print("firstname :" + self.firstname)
        print("lastname : " + self.lastname)
        print("likes : " + str(self.likescount))
        print("Friends : ")
        for name in self.friendslist:
            print("  -" + name)
print()
#istantiate or create object which is userOne
userOne = SocMedUser("sean", "sta ana", 300 , ["jessa" , "mae", "karl", "josh"]) #passed these arguments to the parameters given above
print("WELCOME TO FACEBOOK")
userOne.introduction() # called this function from our class constructor
print()
userOne.fullInfo() #called this function from our class constructor
