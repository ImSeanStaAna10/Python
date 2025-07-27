
#LIST OF ITEMS LIKE ARRAYS
courses=["BSCS","BSIT","BSIS","BSTM","BSHM","BSIT"]
x =["BSBA" , "BSCMPE"]
y = courses + x

#sort use to sort the values in the list its either ascending or descending order
alphabeth = ["z", "A", "O", "C", "E", "B" ]
#list.sort() is used for ascending
alphabeth.sort()
print(alphabeth)
#list.sort(reverse=True) is used for descending order
alphabeth.sort(reverse=True)
print(alphabeth)

#this is called nested list you can add a list inside  list and you can manipulate it
food = ["burger" ,"coke", "fries",[["hotdog","ice cream"], "coffee"]]
# in this their indexes starts with 0 1 2 3 even if you have a list inside your list it counts as 1 index only
print(food[3])
print(food[3][0][0])

#reverse is used if you want to make your items in the list in reverse
courses.reverse()

#this append adds vthe values of x to th courses variable because its specified whcih one is would be appended which is x
#its like you add the value of courses varibale with x variable
courses.append(x)

#this makes a copy of a specific variable or identifier example I want a copy of the list in courses
#for you to copy it just used .copy() method
coursecopy = courses.copy()

#ADDING OBJECT IN THE SPECIFIED INDEX IN THE LIST
courses[2] = "hotdog"

#ADDING OBJECT IN THE LIST WITHIN ITS END OR DULO PART
courses.append("BSCRM")

#INSERTING OBJECT THAT IS ALREAD IN THE ARRAY OF LIST TO A SPECIFIED INDEX
courses.insert(1,"BSTM")

#DELETING AN ITEM INSIDE A LIST
courses.remove("BSTM")

#SPECIFYING THE WHOLE LENGHT OF CURRENT LIST
print(len(courses))

#TO DISPLAY THE LIST
print(courses)
print(coursecopy)
print(y)
print(x+courses)

#pop deletes the item based on their index but when index is not specified the last item in the list ill be deleted
courses.pop()

#del deletes a item based on their index but when index is not specified the whole list itself will be deleted
del courses[2]

#clear use to clear the values inside the list
courses.clear()

#TO INDICATE SPECiFIED INDEX YOU WANT TO DISPLAY IN A LIST BY START - END EXAMPLE IS YOU WANT ONLY TO DISPLY FROM
#INDEXX 1 - 5 ONLY  SPECIFIED
print(courses[0:7])

# tuples cannot be reassigned only read an delete one by one use as constants like for formula
courses =("BSBA", "BSHM", "BSCRIM")
#courses[2] = "bstm" / this one errorrs since we cannot reassign in tuples
print(courses[1])

# convertion of list to tuple and tuple to list
courses =["BSBA", "BSHM", "BSCRIM"]
courses = list(courses)
courses = tuple(courses)
print(courses)


print()

letters = ["A", "B", "C","D"]
copy = letters.copy()
both = letters,copy
print(both)

#append example
group1 = ["sheena", "mikha", "colet", "aiah", "stacy"]
group2 = ["maloi", "colet","aiah","gwen"]
group1.append(group2)
print(group1)


