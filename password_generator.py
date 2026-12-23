
"""
CODSOFT INTERNSHIP - TASK 3
PASSWORD GENERATOR
"""

import secrets
import string

print("PASSWORD GENERATOR")

length = int(input("Enter password length: "))

print("\nChoose password complexity:")
print("1. Easy")
print("2. Medium")
print("3. Strong")

choice = input("Enter your choice (1-3): ")

if length <= 0:
    print("Please enter a valid password length.")

else:
    if choice == "1":
        characters = string.ascii_lowercase + string.digits

    elif choice == "2":
        characters = string.ascii_letters + string.digits

    elif choice == "3":
        characters = string.ascii_letters + string.digits + string.punctuation

    else:
        print("Invalid choice.")
        characters = ""

    if characters:
        password = ""

        for i in range(length):
            password += secrets.choice(characters)

        print("\nGenerated Password:", password)
