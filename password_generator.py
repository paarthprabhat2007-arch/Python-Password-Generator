import random
import string

print("===== ADVANCED PASSWORD GENERATOR =====")

length = int(input("Enter password length: "))

use_letters = input("Include letters? (y/n): ")
use_numbers = input("Include numbers? (y/n): ")
use_symbols = input("Include symbols? (y/n): ")

characters = ""

if use_letters.lower() == "y":
    characters += string.ascii_letters

if use_numbers.lower() == "y":
    characters += string.digits

if use_symbols.lower() == "y":
    characters += string.punctuation

if characters == "":
    print("You must select at least one character type!")
else:
    password = ""

    for i in range(length):
        password += random.choice(characters)

    print("Generated Password:", password)
