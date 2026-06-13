print("Password generator project")
import random
import string

while True:
    try:
        password_length = int(input("Enter the password length: "))
        if password_length < 8:
            print("Password must be at least 8 characters long")
        else:
            break
    except ValueError:
        print("Invalid input! Please enter a number. \n")

characters = string.ascii_letters + string.digits + string.punctuation
password = ''.join(random.choice(characters) for i in range(password_length))
print(password)
print("Password generated")