
"""
CODSOFT PYTHON INTERNSHIP
TASK 3: PASSWORD GENERATOR

Generates a random password based on the
length and complexity selected by the user.
"""

import secrets
import string

print("=" * 45)
print("             PASSWORD GENERATOR")
print("=" * 45)

try:
    length = int(input("\nEnter password length (minimum 8): "))

    if length < 8:
        print("Error: Password must contain at least 8 characters.")
    else:
        print("\nSelect Password Strength:")
        print("1. Easy   - Letters and Numbers")
        print("2. Medium - Uppercase, Lowercase and Numbers")
        print("3. Strong - Letters, Numbers and Symbols")

        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == "1":
            groups = [
                string.ascii_letters,
                string.digits
            ]

        elif choice == "2":
            groups = [
                string.ascii_lowercase,
                string.ascii_uppercase,
                string.digits
            ]

        elif choice == "3":
            groups = [
                string.ascii_lowercase,
                string.ascii_uppercase,
                string.digits,
                string.punctuation
            ]

        else:
            print("Error: Please select a valid option (1-3).")
            groups = []

        if groups:
            if length < len(groups):
                print("Error: Password length is too short.")
            else:
                password = [
                    secrets.choice(group) for group in groups
                ]

                all_characters = "".join(groups)

                for _ in range(length - len(password)):
                    password.append(secrets.choice(all_characters))

                secrets.SystemRandom().shuffle(password)

                generated_password = "".join(password)

                print("\n" + "-" * 45)
                print("       PASSWORD GENERATED SUCCESSFULLY")
                print("-" * 45)
                print("Your Password:", generated_password)
                print("Password Length:", len(generated_password))
                print("-" * 45)

                print("Keep your password private!")

except ValueError:
    print("\nError: Please enter a valid number.")

