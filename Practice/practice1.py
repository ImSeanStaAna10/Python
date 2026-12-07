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
print("USER INPUT")
print()
input_name = input("Enter your name: ")
print("Hello, " + input_name + "!")

# User input with type casting
input_age = int(input("Enter your age: "))  # converting user input to integer
print("You are " + str(input_age) + " years old.")  # converting integer to string
print()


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





