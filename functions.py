#functions - are used to organize and divide specific task in a program that will only run when
#it is called

#indentation is important

#creating function

#the function need to define first before we call it
def sayHello(): #function name and arguments
    print("hello") # do something
    print("world")
sayHello() # calling functions by function name for it to run

print()

#arguments or parameters - a value passed inside a function that will be used to perform tasks.
#pararmeters is variable that we can access inside a function
#  then we call it we need a parameter

#example
def sayHello(firstname , lastname): #parameters()
    print("hello, "+ firstname + lastname)
firstname= input("Enter firstName: ") # you can use input ask for the users input
lastname = input("Enter LastName: ")
sayHello(firstname , lastname) #arguments we pass it inside our function parameter
print()

def course(courses): # here we ask for a courses as paramater
    print("your college course is " +courses) # once we already passed the argument it wil going to print the txt below
courses = input("what is your college course?") # the users answer will be passsed on parameter which is courses
course(courses) # for it to run we call the funtion and passed the users answers or what we call argument  to the parameter


#return values - is a value returned after a function is done by executing it is to used to get results from a function that computes or does something that needs a result.
#value na iababalik ng function satin kapag may ginawang computation sa loob ng function
#it uses return key word

#example1 using return value this will return the result of the computation
# ask for user input
num0ne = int(input("enter first number : "))
numTwo = int(input("enter Second number: "))
#creating a functions
def add(numOne,numTwo):
    return numOne + numTwo #it will return the given arguments which is 5 + 8 and the result will be asigned in the varibale sum
def subtract(numOne, numTwo):
    return numOne - numTwo
def divide(numOne, numTwo):
    return numOne / numTwo
def multiply(numOne, numTwo):
    return numOne * numTwo
#operation or calling a function and returning arguments
sum = add(num0ne,numTwo)
minus = subtract(num0ne , numTwo)
division = divide(num0ne,numTwo)
multiplicaton = multiply(num0ne, numTwo)
#display result
print(sum)
print(multiplicaton)

print()

#example2
age = int(input("enter age :"))
def isLegalAge(age): #our function ask for paramter age
    if age >=18: # we have here a condition and it will define if the condition is true or false
        return True
    else:
        return False
print(isLegalAge(age)) #and we call our function so it will check if the condition is True or False
print()

#example3

#challenge , square a number using function w/parameter
def square(num): #we ask parameter num
    return num * num

num = int(input("Number : "))
squared = square(num) #calling our function
print(squared)
print()


#example 2

number = int(input("Enter a Number : ")) #ask for user input
# create a function
def square(num): #parameter num
    return num * num

#operation or calling a function
squared = square(number) #this argument will passed to parameter and return the result value

print(squared)



