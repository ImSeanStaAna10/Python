#understanding conditional statements
#statement that make our program smarter
#it makes the program to decides on waht to do in certain conditions

#Conditional Operators - used to compare values inside a conditional statements
#indentation is important

# IF statement - used when dealing 1 condition
# indentation also refers if the statements are include in conditional statement in the program
age = int(input("what is your age?"))
if age >= 20:
    print("you are qualified")
print("thank you for answering")
print()

# IF-Else statement - used when dealing with two conditions
# if the first conditition does not meet , it will proceed to else
age = int(input("what is your age?"))
if age >= 20: #once na nag true tong condition hindi na mag ra run ang else statement but if nag false ma po proceed sya sa elif or else statement
    print("you are qualified")
else:
    print("sorry not qualified")

print()

# IF-ELIF-ELSE STATEMENT - used when dealing with three or more conditions
age = int(input("what is your age? "))
if age >= 18: # kapag di to nag true mag po proceed sya sa elseif or elif
    print("you are allowed")
elif age >= 16: #kahit ilang elif pwede as long as hindi na me meet ang condition or false mag pro proceed sya hanggang else
    print("you need parental consent")
else: # if hindi na meet a conditions ng if and elif else will be printed
    print("sorry kids are not allowed")

print()

#nested conditional statement - used when dealing condititions inside a condition
#example 1
age = int(input("enter your age : "))
height = int(input("enter your height : "))
if age >= 18: # it will be read first if this true it will proceed to the nested conditional statements until the condition meet if not it will proceed to else
    if height >= 176:
        print("tall and average")
    elif height >= 150:
        print("average and legal age")
    else:
        print("short and legal age")
else:
    print(" too young")

print()

# NOT keyword - used to invert condition value
#babaliktarin ang condition
age = int(input("enter your age : "))
if not age >= 18: # kung babasahin , kabaliktaran ng condition kapag may not keyword
    print("bata kapa")
else:
    print("matanda kana") #that is why when you input 19 the result will be "matanda kana" as the condition has inveted to age<=18
print()

#Logical operators -  used to include 2 or more conditions in one line
# AND - both condition must be true
# OR - either condition must be true
# example 1 using AND
username = input("enter your username : ")
password = input("enter your password :")
if username == "seansaint10" and password == "sean123" :
    print("you have now access ")
elif username == "seansaint10" and not password == "sean123" :
    print(" wrong password , Remember password ? ")
else :
    print("access denied")
print()

#example# 2 using OR

#sabi ng teacher need ng school id or coe
schoolID = input("do you have school id? ")
coe = input("do you have coe?")
if schoolID == "yes" and coe == "yes":
    print("you can enter the room")
elif schoolID == "yes" or coe == "no":
    print("you can still enter the room")
elif schoolID == "no" or coe == "yes":
    print("you can still ente the room ")
else:
    print("you cannot enter the room")
print()

#collection of conditional statements - used to check an item if its in a collection (list and tuples)
bag = ["wallet" , "phone", "gun" ] #this is a list

if "gun" or "phone" in bag : #lets check if there is a gun and phone in a list
    print("huli ka!!") #note kahit isa lang sa mga value sa list ang na identify ng conditional statements mag tu true paren
else :
    print("okay wala")

print()



#GRADE AVERAGE PROGRAM ACTIVITY
print("Enter Grades in each subject")

math = int(input("MATH GRADE :"))
science = int(input("SCIENCE GRADE : "))
english = int(input("ENGLISH GRADE : "))

total = math + science + english
totalAverage = total / 3

print(totalAverage)

print()

if totalAverage > 100 or totalAverage <= 50 :
    print("invalid grade")
elif totalAverage >= 98 :
    print("with highest honors")
elif totalAverage >= 95 :
    print("with high honors")
elif totalAverage >= 90:
    print("with honors")
elif totalAverage >= 75:
    print("passed")
else:
    print("failed")