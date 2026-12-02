#Day 3 - Treasure Island Game
print(
'''*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/[TomekK]
*******************************************************************************'''


)




print("Welcome to Treasure Island.\nYour mission is to find treasure.")

# level 1
crossroad = input("You are at a crossroad. Where do you want to go?\nType 'left' or 'right': ").lower()

# level 2
if crossroad == "left":
    lake = input("You've come to a lake. There is an island in the middle of the lake and a boat near your side of the shore.\nType 'wait' to wait for a boat to cross the shore or type 'swim' to swim across the lake: ").lower()
else:
    print("You end up lost in a forrest.")

# level 3
if crossroad == "left" and lake == "wait":
    door = input("You arrive at the island unharmed. There is a house with 3 doors, orange, blue and gold. Which do you choose? Type 'orange', 'blue' or 'gold' to choose a door: ").lower()
elif crossroad == "right" or lake == "swim":
    print("Game over...\nThanks for playing.")
else:
    print("Your start swimming across, however sharks appear out of no where and eat you. Too bad...WHOMP WHOMP")
    print("Game over...\nThanks for playing.")

if crossroad == "left" and lake == "wait" and door == "gold":
    print("You've STRUCK GOLD, You've completed the treasure adventure.Well done Adventurer")
else:
    print("So close, but your journey comes to an end.")
    print("Game over...\nThanks for playing.")
