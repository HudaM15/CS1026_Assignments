# Name: Huda Mohiuddin
# Date: Monday, February 2, 2026.
# This program generates a random tabletop roleplaying game character.
# It rolls dice to create six ability scores, determines the character's
# strongest ability, assigns an appropriate class, and calculates the
# bonus for that highest ability score.

import random

# This string will store all six ability scores as two-digit numbers
ability_string = ""

# Generate six ability scores
for i in range(6):
    # Roll four six-sided dice
    roll_1 = random.randint(1, 6)
    roll_2 = random.randint(1, 6)
    roll_3 = random.randint(1, 6)
    roll_4 = random.randint(1, 6)

    # Determine the lowest roll so it can be dropped
    lowest = roll_1
    if roll_2 < lowest:
        lowest = roll_2
    if roll_3 < lowest:
        lowest = roll_3
    if roll_4 < lowest:
        lowest = roll_4

    # Sum of the three best rolls
    score = roll_1 + roll_2 + roll_3 + roll_4 - lowest

    # Append the score to the ability string, ensuring two digits
    if score < 10:
        ability_string += "0" + str(score)
    else:
        ability_string += str(score)

# Determine each ability score from the string using slicing
charisma = int(ability_string[0:2])
constitution = int(ability_string[2:4])
dexterity = int(ability_string[4:6])
intelligence = int(ability_string[6:8])
strength = int(ability_string[8:10])
wisdom = int(ability_string[10:12])

# Assume charisma is the highest ability to start
highest_score = charisma
highest_ability = "Charisma"

# Compare each ability score to find the highest one
if constitution > highest_score:
    highest_score = constitution
    highest_ability = "Constitution"

if dexterity > highest_score:
    highest_score = dexterity
    highest_ability = "Dexterity"

if intelligence > highest_score:
    highest_score = intelligence
    highest_ability = "Intelligence"

if strength > highest_score:
    highest_score = strength
    highest_ability = "Strength"

if wisdom > highest_score:
    highest_score = wisdom
    highest_ability = "Wisdom"

# Determine the character's class based on their highest ability
if highest_ability == "Charisma":
    character_class = "Sorcerer"
elif highest_ability == "Constitution":
    character_class = "Barbarian"
elif highest_ability == "Dexterity":
    character_class = "Rogue"
elif highest_ability == "Intelligence":
    character_class = "Wizard"
elif highest_ability == "Strength":
    character_class = "Fighter"
else:
    character_class = "Druid"

# Calculate the bonus associated with the highest ability score
if highest_score == 18:
    bonus = "+4"
elif highest_score == 16 or highest_score == 17:
    bonus = "+3"
elif highest_score == 14 or highest_score == 15:
    bonus = "+2"
elif highest_score == 12 or highest_score == 13:
    bonus = "+1"
elif highest_score == 10 or highest_score == 11:
    bonus = "+0"
elif highest_score == 8 or highest_score == 9:
    bonus = "-1"
elif highest_score == 6 or highest_score == 7:
    bonus = "-2"
elif highest_score == 4 or highest_score == 5:
    bonus = "-3"
else:
    bonus = "-4"

# Print the character's highest ability and recommended class
print(f"The character's highest ability score is {highest_ability}: {highest_score}.")
print(f"The recommended character class is: {character_class.upper()}.")
print()

# Print all ability scores in a formatted list
print(f"The {character_class} has the following stats:")
print(f"{'Charisma:':15} {charisma}")
print(f"{'Constitution:':15} {constitution}")
print(f"{'Dexterity:':15} {dexterity}")
print(f"{'Intelligence:':15} {intelligence}")
print(f"{'Strength:':15} {strength}")
print(f"{'Wisdom:':15} {wisdom}")

# Print the bonus for the highest ability
print(f"They get a {bonus} bonus to {highest_ability}.")
