import random
import string

print("===== Password Generator =====")

length = int(input("Enter the password length: "))

characters = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(length):
    password += random.choice(characters)

print("\nGenerated Password:")
print(password)

while True:
    choice = input("\nGenerate another password? (yes/no): ").lower()

    if choice == "yes":
        length = int(input("Enter the password length: "))
        password = ""

        for i in range(length):
            password += random.choice(characters)

        print("\nGenerated Password:")
        print(password)

    elif choice == "no":
        print("Thank you for using the Password Generator!")
        break

    else:
        print("Please enter 'yes' or 'no'.")
