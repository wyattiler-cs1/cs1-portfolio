#UsernameAndPassword.py

"""This program will read a text containing usernames and passwords.
It will then prompt the user to enter their username and password."""


usernamelist = []
passwordlist = []

with open("usernamesAndPasswords-2.text", mode = "r") as logins:
    for user in logins:
        usernames, passwords = user.split()
        
        usernamelist += [usernames]
        passwordlist += [passwords]


entryusername = input("Username:")

if entryusername not in usernamelist:
    print(f"{entryusername} is not found.")

if entryusername in usernamelist:
    entrypassword = input("Passwords:")
    if entrypassword not in passwordlist:
        print("Invalid password")
    if entrypassword in passwordlist:
        print("Login successful.")