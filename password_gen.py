import random
import string

# letters_upper = string.ascii_uppercase
# letters_lower = string.ascii_lowercase
# number = str(range(0, 9))
# special = string.punctuation

combo = string.printable
number_of_passwords = int(input("Enter the number of passwords needed: "))
password_length = int(input("Enter length of characters: "))

password = ""
for y in range(number_of_passwords):
    password = ""
    for x in range(password_length):
        password +=random.choice(combo)

    print(password)
