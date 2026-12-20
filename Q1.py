# Question 1 - Username Validation

username = input("Enter username: ")

if username.strip() == "":
    print("Invalid username - username cannot be empty.")
elif len(username) < 5:
    print("Invalid username - enter at least 5 characters.")
elif username.lower() == "admin":
    print("Invalid username - admin is not allowed.")
else:
    print("Valid username.")
