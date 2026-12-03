import random
choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for scissors."))

# define choices below and set variables

#Rock
rock = ("""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")
#
# #Paper
paper = ("""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")
#
# #Scissors
scissors = ("""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")



# create logic for the computer to choice a random choice (use random radiant)

computer_choice = random.randint(0,2)

#print computers choice
print("Computer chose:\n")
print(computer_choice)

if computer_choice == 0:
    print(rock)
elif computer_choice == 1:
    print(paper)
else:
    print(scissors)

# print users choice
print("You chose:\n")
print(choice)

if choice == 0:
    print(rock)
elif choice == 1:
    print(paper)
else:
    print(scissors)

#logical if statements to determine who own and print message in console

if choice == 0:
    if computer_choice == 0:
        print("It's a draw.")
    elif computer_choice == 1:
        print("Computer wins!")
    else:
        print("You win!")
if choice == 1:
    if computer_choice == 1:
        print("It's a draw!")
    elif computer_choice == 0:
        print("You win!")
    else:
        print("Computer wins!")
if choice == 2:
    if computer_choice == 2:
        print("It's a draw.")
    elif computer_choice == 0:
        print("Computer wins!")
    else:
        print("You win!")


