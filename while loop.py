# While loop - a statement that repeat a block of code as long as its condition is fullfiled or true and stop only when the condition becomes false
# remember identation is important
age = int(input("what is your age? "))
#12
while age < 18: # habang na mi meet ang condtion it will print the statement above or ira run nya lang yung nasa loob
    print("still young : " + str(age)) # after ma execute to next step is
    age = age + 1 #i execute nya to pabalik sa while condition, hanggang sa di na mameet ang condition, mag iistop or proceed sa else lang ang program once na meet na ang condition
else:  # is added to the bottom of while loop para ma execute nya ang code when the loop is done or the condition is di na na meet
    print("legal age :" + str(age))

print()

#While loop in collections can be used to access every item in a collection (list and tuples) since it is indexed and ordered
studentID = [200219, 2002110, 200211 ,2002112] # list
i = 0 # starting count every index in the list
while i < len(studentID) :
    print(studentID[i]) # i represent per index
    i = i + 1 #habang nag true ang condition sa while mag aadd lang sya ng mag add sa i every loop hanggang sa mag stop because hindi na na met ng while yung condition
print()

studentNames = ["sean", "karl", "john", "steve"]
i = 0
while i < len(studentNames):
        print("i found " + studentNames[i])
        i = i + 1


print()

# break keyword - used to stop the loop no matter what the condition is.
while True :
    print("Hello World")
    break # it will stop the loop

print()

#CONDITIONS IN WHILE LOOP - you can use any conditional statement inside a while loop
print("crush kaba ng crush mo?") #question
while True : # true is used for it to loop again and again when the answer or condition is di pa na mi meet
    answer = input("Answer :") # here it ask for the users answer
    if answer == "yes" : # uses conditonal statements if , kung ang answer daw ay equals sa "yes" mag pi print ang correct and then mag stop ang loop because of break keyword
     print("correct")
     break #its stops the loop once na meet na ang condition ng conditional statement
    else: #else runs everytime di na memeet ang condition the it ill print the propmt below
      print("mali ka boy")

      print()

#ANOTHER EXAMPLE

#Even number is divisible by 2
#Odd number is not divisible by 2
#Mdodulo % - remainder
#note goal here is to identify which are the odd and even in that list number

numbers = [1,2,3,4,5,6,7,8,9,10] #here we have list of numbers

i=0

while i < len(numbers): #habang yung i daw is less than sa value of lenght ng numbers which is 10 , is mag ra run ang conditional statements sa baba
    if(numbers[i] % 2 == 0): # here it tries to identify which of the numbers is even or odd by dividing one by one in to 2 as even numbers dont have remainder or 0 remainder
        print("Even number : " + str(numbers[i]))
    else:
        print("odd number : " + str(numbers[i]))
    i = i + 1 # it will adds 1 to the i every loop until hindi na mamet ang condition ng while
    print()

#MATH QUIZ GAME

print("In mathematics is odd is divisible by 2? true or false?")
print()
lives = 3 #lives of the player
correctAnswer = "false"
while lives > 0 : # while condition says, habang yung lives is less than to 0 mag ru run ang conditional statement sa baba
    tanong = input("sagot here : ")
    if tanong == correctAnswer  : #if na meet itong conditional statement it will print YEHEY TAMA KA and then the loop will stopped by the break keyword
        print("YEHEY TAMA KA!!")
        break # it will stop the loop when you get the correct answer
    else : # everytime the conditional statement does not meet the condition it will proceed to else which evry wrong answer prints "engk mali ka boy and deduct a -1 lives
        print("engkkk !! MALI KA BOY")
        lives = lives - 1 #condition that deducts the lives with 1 every loop until it does not meet the condition of while statement
else: # after you loss all lives i will print you lose since all the chances are already used
    print("YOU LOSEEEEEE!!!!")




