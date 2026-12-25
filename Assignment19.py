import random
def generateRandomPassword(length):
    CA="ABCDEFGHIJKLMNOPQRSRTUVWXYZ"
    SA="abcdefghijklmnopqrstuvwxyz"
    DG="1234567890"
    SS="@#$%&!*_"
    character=CA+SA+DG+SS
    password="".join(random.choice(character) for i in range(length))
    return password

length = int(input("Enter a Limit for Password -- "))
print(f"Random Password is -- {generateRandomPassword(length)}")