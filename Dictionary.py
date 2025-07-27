#dictionay colection of key pairs thar is unordered changable and indexed
studentOne= {
    "name" :"Sean",
    "course":"BSCS",
    "age" :20
}
studentTwo= {
    "name": "chandrick",
    "course": "BSIS",
    "age": 20
}

#printing dictionary  ways
print(studentOne)
print(studentOne)

#printing by specifying key values using square bracket
#remember that key  are the identifyier of the value in a dictionary here "name' is the key as its identifeies the sean is a name
print(studentOne['name'])

#you can alo use GET to read a dictionary specifying a key values
print(studentTwo.get("course")) # it will print the course of studenTwo

#Assigning dictionary items
#you can change a value of certain item in dict by specifying the key value and using = operator
studentTwo["name"] = "karl"
print(studentTwo.get("name"))
print(studentTwo)

#dictionary lenght - you can check the number of items(keypairs) in a dictionary by using len()
# the key pairs inside a dictionary is counted as 1 even they paired they count as one
print(len(studentOne)) # he reslt is 3 because it have 3 key pairs inside a dict

#dictionary ADD items -  you can add items on dict just by asssigning a non-existent key value in the dictionary
studentTwo["section"] = "3b" # This syntax adds  another keypairs inside a dict
print(studentTwo.get("section"))
print(studentTwo)

#Dictionary deleting - using pop it deletes an item ased on their key
studentOne.pop("name")
studentTwo.pop("name")
#here both keypair- name in dict studentOne and studentTwo delete
print(studentOne , studentTwo)

#dictioary deleting items by Popitem()
#it deletes the last inserted item in dictionary
studentTwo.popitem()
print(studentTwo) #here the section will e deleted since its the last item on our dictionary studentTwo

#dictionary clearing - clear() it clears the entire keypairs value in a dict
#remember that it does not delete the entire variable , it only deletes the values and key pairs inside a dict inshort the varibale name studentOne and StudentTwo will remain existing
studentOne.clear()
studentTwo.clear()
# here i add another variable studentThree just to see what will happen to S1 and S2 when we clear it
studentThree = studentOne , studentTwo
print(studentThree)

#dictionary copying - copy() copies the whole dictionary which can be euse or assigned in another variballe of dictionary
customerOne = {
"food" : "chicken, rice",
"drinks" : "coke",
"dessert" : "cake"
}
customerTwo = customerOne.copy() #here i jut copied the order of customerOne since CustomerTwo wants the same order as C1
print(customerTwo) #the result will be same as customerOne as we just copied it
# here below we used casting to print the customerTwo's order
# we cast dict to str since we cannot concatinate str to dict
print("customerTwo's order : " + str(customerTwo))

#Getting all keys in dictionary keys() - it returns a list that contains all the keys inside your dictionary
#remember again i keypairs key and key values are different "key" is serves as identifier to the values
print(customerOne.keys()) # the result will be all the kes used in the dictionary

#getting all values  in dictionary values() - it returns a list that contains all the values inside your rdictionary
print(customerOne.values()) #the result will be all the values of all of your "keys" in your dictionary

#list of dictionaries - you can put the ddictionaries inside a list
# now you can do a lot of list functions like seaching by index
customersOrder =  [customerOne , customerTwo] # now the dictionaries is now inside the list
print(customersOrder[1].get("dessert")) #the result will e cake because the index of  customerTwo dictionary inside the list is 1 and then we get the value of dessert by get function

print()

#nested dictionaries or dictioanies inside a dictionary
print("WELCOME TO SEAN WEDDING CATERING!")
print()
foodPkg1 = {
    "meal" : "rice" "chicken" "soup" ,
    "drinks" : "coke" "water" ,
    "dessert" : "cake" "smoothy"
} #we nest this dictionary inside the booking1 dictionary using "foodOrder" key

booking1 ={
    "client":"mr/ms. bernal",
    "venue": "jones place resort",
    "pax": "150 pax",
    "food": foodPkg1 # this is the dictionary we nested
} ##this is another dictionary we used and here we will be nest the foodpkg1 dictionary

print(booking1) #the result will be, the keypairs and values of the foodpkg1 dictionary will be printed as we nest it and call it in other dictionary
print()
print(booking1.get("client"))
print(booking1.get("food"))
