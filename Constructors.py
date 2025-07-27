#constructors - are used to iniatialized an object or simply put values on its attributes when its created
# init means initialized
# _init_ function is called when an object is created it is used as a consstructor
#self parameter in __init__ - is pertaining to itsled the object is being created
class Character:
    def __init__(self,name,hp,mp,atk,lvl):
        self.name =name # this name is equls to argument or parameters that we were going to pass
        self.hp =hp # self keyword is referring to itself/object created
        self.mp = mp
        self.atk = atk
        self.lvl = lvl
        print("Created charcter ")
        print()
# we create here the object or character and we reference our constructor above so we can passed the arguments in given parameters in our classc character to its function
heroOne = Character("sabo", 100, 100, 100, 100) # this is the arguments that we will pass in our constructors fucntions parameters
print("HERO ONE")
print("NAME: "+ heroOne.name)
print("HP : "+  str(heroOne.hp))
print(heroOne.mp)
print(heroOne.atk)
print(heroOne.lvl)

print()
# example 2
# here I create a list calling the attributes of heroTwo object , and iterate it using for loop , instead of printing it one by one
#create or instantiate object and passed a value to parameters
heroTwo = Character("luffy", 100, 100,100, 100 )
heroTwo = [heroTwo.name ,heroTwo.hp,heroTwo.mp, heroTwo.atk , heroTwo.lvl]
for attr in heroTwo:
    print(attr)


    age = int(input("what is your age?"))

    if age >= 20:
        print("you are allowed to join us")
    else:
        print("you are not 20 so you cannot join us")
