#arguments or parameters - are that passed inside a function that will be used to perform task
from itertools import product


#arbitrary arguments (*args) - used if you don't know exactly knows how many arguments is needed to pass in your function
# PS: arguments that is passed in will be considered as tuple allowing it to be iterated using a loop

def sayHello(*names): #arbitray aguments kasi di ko alam ilang arguments need ko haha
    for name in names: #uses for loop to iterate the values that passed in our function since it is considered as a tuple
        print("hello " + name)
#sayHello(input("Enter name: "))
sayHello("sean", "raf", "carl")# we can pass infinite amouunt of argument in the fucntion since we use arbitrary argument
print()

def things(*product):
    for items in product:
        print(items)
things("century tuna", "corned beef", "mega sardines")
print()


#keyword arguments (kwargs) - is an alternative way for sending arguments inside a function by specifying the paramter name in nocertain order
#often used in combination with arbitrary arguments or if you dont know the order of the arguments in the function
def myFamily(firstname , lastname):
    print(firstname +" "+ lastname)
myFamily(lastname="Sta Ana", firstname="sean") #we use keyword para kahit wala sa order yung ipapasa anting arguments is gaganap paren ang function basta tig isa lang ng argument
print()

# note bawal dalawang arbitrary argument sa isang function

#example 2
def sayHello(*firstnames , lastname, middle):
    for name in firstnames:
        print(name +" "+ middle +" "+ lastname)
sayHello("sean","karl","jeric", middle='B',lastname = "Sta Ana")  #nag use tayo ng keyword which kahit baliktad natin icall yung values sa parameter is okay lang gagana paren)
print()

#arbitrary keyword arguments (**kwargs) - used when you are uncertain or di ka sure on what parameter name you want to pass

def printStudent(**student ):
    print(student["name"])
    print(student["age"])
    print(student["course"])
printStudent(name = "sean", age= "20",course = "bscs" )
print()

#summation program

def addSum(*numbers): #nanghihingi ka ng infinite numbers kase u used arbitrary argument
    sum = 0
    for number in numbers:
        sum = sum + number
    return sum
print(addSum(1,2,3,4,5,6,7,8,9,10))