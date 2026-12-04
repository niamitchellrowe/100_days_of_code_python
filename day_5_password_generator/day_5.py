# Day 5 - Password Generator
import random
print("Welcome to the password Generator.\nFollow the steps below to get started.")

# list comprehension to get alaphabet lists
lowercase_alphabet = [chr(i) for i in range(ord('a'), ord('z') + 1)]
uppercase_alphabet = [chr(i) for i in range(ord('A'), ord('Z') + 1)]

# join to combine lower and uppercase alphabets
full_alphabet_list = lowercase_alphabet + uppercase_alphabet

# hard cooding number list - helps with str concatenation later on
num_list = ["0", "1", "3", "4", "5", "6", "7", "8", "9"]

# symbols list
symbols = ["'","[","]","{", "}",":",";","<",">",".","?","/","*","&","$","@","!","%","^","(",")","-","|","`","~","£"]

random_alphabet = random.choice(full_alphabet_list)
random_number = random.choice(num_list)
random_symbol = random.choice(symbols)

letters_amount = int(input("How many letters would you like in your password?"))
numbers_amount = int(input("How many numbers would you like in your password?"))
symbols_amount = int(input("How many symbols would you like in your password?"))



count = 0
password = ""
while count != letters_amount:
    for letters in range(len(full_alphabet_list)):
        new_random_alphabet = random.choice(full_alphabet_list)
        password += new_random_alphabet
        count += 1
        break


count = 0
while count != numbers_amount:
    for nums in range(len(num_list)):
        new_random_number = random.choice(num_list)
        password += new_random_number
        count += 1
        break


count = 0
while count != symbols_amount:
    for nums in range(len(symbols)):
        new_random_symbol = random.choice(symbols)
        password += new_random_symbol
        count += 1
        break


print(f"Your password is: {password}")

shuffled_password = ''.join(random.sample(password, len(password)))
print(f"Your shuffeled password is: {shuffled_password}")
# print(new_random_number)