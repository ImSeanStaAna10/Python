#SETS if sets it uses curly braces if list it use square brackets if tuples its uses parenthesis
#BAWAL BSAHIN INDIVIDUALLY
#randomly unordered and unindexed

courses = {"BSIT", "BSCS", "BLIS"}

#YOU CAN READ SETS BY PRINT and U can use len to read how many values inside the set
print(len(courses))

#add fucntion -  in set you cannot read or change a value unlike in list that you can but you can add an item in set
courses.add("BSCRIM")
print(courses)

#update fucntion - allows multiple items to be added at the same time in the set
#extensions = ["BSPYSCH", "BSTM", "BSBA"]
#courses.update(extensions)
# note you can directly put all the updated values nside update function
print(courses)

#delete by using remove function
#but if you remove something that s is not existing in the set it will not counted as error just a key error that show on console
#you can also use discard function becase wala syang pake if may error or wala yung hinahanap nyo sa set
#courses.discard("BSTM")
courses.remove("BSCS")
print(courses)

#you can also use pop function to delete the first value in the set is the one will be deleted
courses.pop()
print(courses)

#clear fucntion - it deletes all the values inside the set or in a set
#considered empty set or walang laman
#courses.clear()
print(courses)

#copy function - same in the list if you want to copy a certain variable just like the same
#sequence is important our code is read by top to bottom
coursescopy = courses.copy()
#here I add another course in course variable But it is not copied since we declare our copy-function before we added another course in courses variable so what is in the courses varibale will be copied
courses.add("BSOA")
print(coursescopy)
print(courses)
#another example of sequencing
evenNumbers = {2,4,6,8,10}
evenNumbers.add(12) #pag nauna ka mag declare dito palang is once na nag copy ka is masasama na to kase yung sequence is top to bottom na riread
setTwo = evenNumbers.copy()
evenNumbers.add(12)
print(setTwo)
#example 2
subjects = {"math", "science", "english"}
subjects.add("mapeh")
copysubjects = subjects.copy()
print(copysubjects)

#purpose of set is relationship with another set

#union fucntion pinagsama ang dalawang set
#returns a set containing all the values of TWO SETS
# if there is a parent value or the same value it still print one value
# example i have both named sean in boy and girl set
# even it both have when we print, it will print only one sean
boy = {"sean", "aj", "karl"}
girl = {"mae", "jessa", "aiah", "colet", "sean"}
names = boy.union(girl)
print(names)

# difference set it only returns the values that only exist uniquely in th first set
# here g1 and g2 does have the same value of colet and aiah so the first set will gonna delete the values that the second set have and will only display the unique values in first set
group1 = {"sheena", "mikha", "colet", "aiah", "stacy"}
group2 = {"maloi", "colet","aiah","gwen"}
bini = group1.difference(group2)
print(bini)

#intersection where they meet which is colet and aiah
group1 = {"sheena", "mikha", "colet", "aiah", "stacy"}
group2 = {"maloi", "colet","aiah","gwen"}
bini = group1.intersection(group2)
print(bini)

#symmteric difference - only return not the same value of both sets
#the same values will be remove and only unique values will remain
group1 = {"sheena", "mikha", "colet", "aiah", "stacy"}
group2 = {"maloi", "colet","aiah","gwen"}
bini = group1.symmetric_difference(group2)
print(bini)

#disjoint set - returns a boolean wheter two sets have an intersection or not
# if there is no same value it considered as TRUE and if there is FALSE or inshort Disjoint
group1 = {"sheena", "mikha", "colet", "aiah", "stacy"}
group2 = {"maloi","gwen"}
bini = group1.isdisjoint(group2)
print(bini)

#subset - returns a boolean wheter the left set is contained in the right set
# its need that the first set is the base and second set is the subset you based there if the values of the first set and 2nd set are same or consider there is a same values on it
# its like main/first set where u should base and 2nd set as subset
numbers = {1,2,3,4,5,6,7,8,9,10}
evenNumbers = {2,4,6,8,10,1}
print(evenNumbers.issubset(numbers))

#superset - kabaliktaran ng subset
numbers = {1,2,3,4,5,6,7,8,9,10}
evenNumbers = {2,4,6,8,10}
print(numbers.issuperset(evenNumbers))

#casting sets
# always practce casting covertions

numbers = {1,2,3,4,5,6,7,8,9,10}
numbers = list(numbers)
numbers.append(11)
numbers [0] = "drick"
#numbers = tuple(numbers)
#numbers [0] = ("drick")
print(numbers)






