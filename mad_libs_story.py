# Create a Mad Lib story

# Declare Variables
mythicalAnimal = "dragon"
characterName = "Flare"
age = 1000
secondCharacterName = "Getoff"
secondCharacterJob = "butcher"
place1 = "sea"
place2 = "city"
pluralNoun1 = "trees"
pluralNoun2 = "bushes"
action = "fight"
adj1 = "happy"
adj2 = "unpleasant"
pastTenseVerb1 = "ate"
pastTenseVerb2 = "sounded"
char = 'a'

# Create the story
story = "Once upon" + char + " time, there was" + char + " " + adj1 + " "+ mythicalAnimal + " named " + \
        characterName + ". " + characterName + " was " + char + " " + str(age) + " years old lived by the " + \
        place1 + ". He " + pastTenseVerb1 + " " + pluralNoun1 + " and " + pluralNoun2 + ". People thought " + \
        characterName + " was too " + adj1 + ". The people sent " + secondCharacterName + ", the village's " \
        + secondCharacterJob + ", to " + action + " the " + mythicalAnimal + ". " + characterName + " thought that " \
        + pastTenseVerb2 + " " + adj2 + ", so he left the " + place1 + ". Now he lives in the " + place2 \
        + " and eats the " + pluralNoun1 + " and " + pluralNoun2 + " there instead."

# Create a password system
password = input("Enter the password: ")
if password == "PythonCoding":
    print(story)
else:
    print("Sorry, that's not the right password. Goodbye.")


