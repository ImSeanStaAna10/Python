#for loop

#remember always the indentation

# For loop is a statement that is commonly used to iterate throug a collection or to execute a block of code in a certain ammount of times
# for loops in a collection - can be used to access every item in a collection (list and tuples) in very easy way.
# this is an example syntax
#for x in collection: #do something

fruits = ["banana", "apple", "orange"]
#this is how u can read that /for every x in fruits
for x in fruits:
    print(x)
   # break # Break keyword - used to stop the loop bago pa matapos yung loop ng mas maag
else: # ibig sabihin nadaanan nya na lahat ng fruits(X) kaya ipiprint na yung else
    print("no more fruits all are read already")
# else in for loop - else is added to the bottom of a for loop so that it can execute code when the loop is done
print()

# Condtions in for loop - u can use any Conditional Statement inside a For Loop

shoeBrand = ["nike", "adidas", "under armour","gucci", "crocs", "bally"]

for brand in shoeBrand:
    print(brand)
    if brand == "crocs": #conditional statement if pag nahanap na yng addidas sa list is mag proceeed na to break
        print("I found crocs")
        break # here tumigil na yung loop as crocs since may conditional statement tayo na yung brand is == sa addidas
else:
    print("icannot find what you are looking")
print()

#example 2
# here hahanapin naten yung odd tsaka even number
numbers = [1,2,3,4,5,6,7,8,9,10]

for number in numbers: # so if every number in the list numbers
     if number % 2 == 0: # kun yung mga number daw na kapag ang remainder ay 0 ay mag pr print ito
         print("even number : " + str(number))
     else:
         print("odd number : " + str(number))
print()

#Range in for loop  -  loops a set of code in a specified number of times.
#for number in range(10):#range how many times you want to execute the print
   # print("hello world")

# account authentication simulation challenge

username = ["seansaint", "dricksean", "cuteako10", "pogisean"] # declaring of list of username and password imagine itas a database of social media app
password = ["sean123", "hotdogsean", "ediwow","ambot"]
#were going to ask the user to input their login information
currEmail = input("Enter email :")
currPass = input("Enter Password :")
#we use for loop to iterate whether the inputted username and paasword of the user match in the list
for account in range(len(username)):
    if currEmail ==  username[account] and currPass == password[account] :
        print("YOU ARE NOW LOGGED IN")
        break
else:
    print("Account not found")
print()

# here belo is example of while loop using conditional staement
while True:
    email = input("Enter your Username: ")
    passcode = input("input your password: ")

    if email == "seansaint" and passcode == "sean123":
     print("You are logged in!!")
     break
     print()
    else:
        print("mali ka ulitin mo")

