# Variable declaration
# snake_case is the standard naming convention for variables in Python
print("VARIABLE DECLARATION")
print()
first_name = "Sean"     # string
student_age = 22        # integer
is_enrolled = True      # boolean
average_grade = 89.5    # floating point number
print()


# Type checking - type() function is used to check the data type of a variable
print("TYPE CHECKING")
print()
print(type(first_name))     # <class 'str'>
print(type(student_age))    # <class 'int'>
print(type(is_enrolled))    # <class 'bool'>
print(type(average_grade))  # <class 'float'>
print()


# Type casting - converting a variable from one data type to another
print("TYPE CASTING")
print()
age_str = "22"
age_int = int(age_str)  # converting string to integer
print(type(age_int))    # <class 'int'>
print()


# User input - input() function is used to get user input from the console
# print("USER INPUT")
# print()
# input_name = input("Enter your name: ")
# print("Hello, " + input_name + "!")

# # User input with type casting
# input_age = int(input("Enter your age: "))  # converting user input to integer
# print("You are " + str(input_age) + " years old.")  # converting integer to string
# print()


# Operators - arithmetic operators are used to perform mathematical operations
print("OPERATORS")
print()
a = 10
b = 10
print("Addition:", a + b)               # 20
print("Subtraction:", a - b)            # 0
print("Multiplication:", a * b)         # 100
print("Division:", a / b)               # 1.0
print("Exponentiation:", a ** b)        # 10000000000
print()


# Comparison operators - used to compare two values and return a boolean value
print("COMPARISON OPERATORS")
print()
x = 10
y = 20
print("Is x equal to y?", x == y)           # False
print("Is x not equal to y?", x != y)       # True
print("Is x less than y?", x < y)           # True
print("Is x greater than y?", x > y)        # False
print()

# Logical operators - used to combine conditional statements
print("LOGICAL OPERATORS")
print()

age = 22
has_Id = True
is_adult = False

can_register = age > 18 and has_Id  # True
print("Can register:", can_register)  # True
can_vote = age >= 18 and has_Id  # True
print("Can vote:", can_vote)  # True

#conditional
if(age >= 18 and has_Id):
    print("You can register and vote.")
    is_adult = True
    print(f"You are an adult?: {is_adult}.")
else:
    print("You cannot register and vote.")
    is_adult = False
    print(f"You are an adult?: {is_adult}.")


# Control flow - if-else statements are used to control the flow of the program based on conditions
print("CONTROL FLOW")
print()

grade = 85
if grade >= 90:
    print("You got an A.")
elif grade >= 80:
    print("You got a B.")
else:
    print("You got a C or lower.")

# Nested if-else statements
print("NESTED IF-ELSE STATEMENTS")

age = 20
is_enrolled = True
if age >= 18:
    print("You are old enough.")
    if is_enrolled:
        print("You are enrolled.")
    else: 
        print("You are not enrolled.")
else:
    print("You are underaged.")

# For loop - used to iterate over a sequence (like a list, tuple, or string)
print("FOR LOOP")
for number in range(1, 6):  # range(start, stop) generates numbers from start to stop-1
    print("Number:", number)


# break statement - used to exit a loop prematurely
# continue statement - used to skip the current iteration of a loop and move to the next iteration
print("BREAK STATEMENT")
for number in range(1, 6):
    if number == 3:
        print("Breaking the loop at number:", number)
        break # for loop will exit when number is 3
       # (continue) # this line will not be executed because of the break statement
    print(number)



# Lists - data structures used to store multiple items in a single variable
print("LISTS")
fruits = ["apple", "banana", "cherry"]

print("Fruits list:", fruits[0])  # prints first index of the list
print(len(fruits))  # prints the length of the list
 
for fruit in fruits:
    print(fruit)  


# tuples - similar to list but immutable or not changeable once you created
print("TUPLES")
colors =  ("red" , "blue" , "white")
# colors[1] = "violet" # error not mutable since using tuple
for color in colors:
    print(f"{color}")
print(f"Colors: {len(colors)}")



# sets -  n Python, a set is a built-in collection of unique and unordered elements, typically written inside curly braces {} (like {1, 2, 3}) or created with the set() constructor.
print("SETS")
# data set
land_animals = {"Dog" , "Cat" , "Chicken"}
air_animals = {"Chicken", "Bird", "Fly" , "Eagle"}

air_animals.add("Owl") # mutable
land_animals.remove("Cat")
print(f"{land_animals},  {air_animals}") # concat
print()

# union sets - combine both dataset
print("UNION SETS")
print(land_animals | air_animals) # union

# intersection - where the data intersected ex: Chicken both data have chicken
print("INTERSECTION SETS")
print(land_animals & air_animals)

# Difference - data in data A that is not in Data B
print("DIFFERENCE")
print(land_animals -  air_animals)
print()



# Dictionary - data structure that stores information in key-value pairs
print("DICTIONARY")
print()

student_one = {
    "name" : "Sean",
    "course" : "BSCS",
    "age" : 22
}

student_two = {
    "name" : "Sean",
    "course" : "BSCS",
    "age" : 22
}


print(student_one["name"]) # accessing

student_one["City"] = "Taguig"

print(student_one["City"])



# PYTHON FUNCTION
print("PYTHON FUNCTION")
print()
def addNumber():
    num1 = 10
    num2 = 10
    result = num1 + num2
    print(result)
addNumber()

print("Sample 2")
print()

num1 = input("Enter Num 1: ")
num2 = input("Enter Num 2: ")

def AddNumber(num1, num2):
    result = int(num1) + int(num2)
    print(f"RESULT: {result}")
    return

AddNumber(num1, num2)

















