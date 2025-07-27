# ObjectOriented Programming - it aims to implement real world objects/entities its attributes and behavior into programming so that we can represent it in our game ,  sofware or applic

# Objects - are anything that has an attribute and a purpose is an object
# example - game characters , reallife people, real lie ojects

# class - used in programming to make a blueprint for our object it will epresent their attribute and purpose.
# example

class Character: #class or serves as a reference/blueprint in making objects
    name = "name"
    hp = 100
    mp = 90
    atk = 50
    lvl = 80

#Creating objects or instantiating
CharacterOne = Character()
Charatertwo = Character()

#changing or reassinging values of the object and our reference blueprint is our class above
CharacterOne.name = "sa D. bo"
Charatertwo.name = "monkey D. Luffy"

#printing objects
print(CharacterOne.name)
print(Charatertwo.name)
