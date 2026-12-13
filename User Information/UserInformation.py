#UserInformation.py

"""This program creates a class containing user information including name, 
address, and email. The user can enter information for as many users as needed."""


class UserInformation:
    """UserInformation class will store first name, last name, street address,
    town, state, and email."""
    
    def __init__ (self, UserFirstName, UserLastName, UserStreetAddress, UserTown, UserState, UserEmail):
        
        self.UserFirstName = UserFirstName
        self.UserLastName = UserLastName
        self.UserStreetAddress = UserStreetAddress
        self.UserTown = UserTown
        self.UserState = UserState
        self.UserEmail = UserEmail
        
        
    def DisplayName(self):
        self.UserFirstName = self.UserFirstName.upper()
        self.UserLastName = self.UserLastName.upper()
        print(f"{self.UserLastName}, {self.UserFirstName}")
        
        
    def DisplayAddress(self):
        self.UserStreetAddress = self.UserStreetAddress.upper()
        self.UserTown = self.UserTown.upper()
        self.UserState = self.UserState.upper()
        print(self.UserStreetAddress)
        print(f"{self.UserTown}, {self.UserState}")
        
entry = input("Enter STOP to end. Press any key + ENTER to continue.")
entry = entry.upper()

count = 0

while entry != "STOP":
    count += 1
    user = UserInformation(input("Enter your first name:"), input("Enter your last name:"), input("Enter your street address:"), input("Enter your town:"), input("Enter your state:"), input("Enter your email:"))
    print(f"User{count}")
    user.DisplayName()
    user.DisplayAddress()
    print(user.UserEmail)
    entry = input("Enter STOP to end. Press any key + ENTER to continue.")
    entry = entry.upper()
    