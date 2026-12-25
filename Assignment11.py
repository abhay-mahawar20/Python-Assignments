import msvcrt as mv
import os
import re

def emailVaildator():
    os.system("cls")
    print("Regex Email Validator Module..")
    data=input("Enter Mailid to Check --")
    if re.match(r"\w+@+\w+\.+\w+",data):
        print(f"Email {data} is Valid Email ID")
    else:
        print(f"Email {data} is Not a Valid Email ID")

def mobileNumberVaildator():
    os.system("cls")
    print("Regex MobileNumber Validator Module..")
    data=input("Enter Mobile Number with Country Code to Check --")
    if re.match(r"^\+[1-9]+\-\d{10}$",data):
        print(f"Phone Number {data} is Valid Phone Number")
    else:
        print(f"Phone Number {data} is Not a Valid Phone Number")

def perfectPasswordVaildator():
    os.system("cls")
    print("Regex Perfect Password  Validator Module..")
    data=input("Enter Password to Check --")
    if re.match(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9])(?=.*[@#$%&_])[a-zA-Z0-9@#$%&_]{8,}$",data):
        print(f"Password {data} is Valid Password")
    else:
        print(f"Password {data} is Not a Valid Password")
    
def MainModule():
    os.system("cls")
    print("Regex Expression Checker Module..")
    print("1. Email Validator")
    print("2. Phone Number With Country Code  Validator")
    print("3. Password Validator")
    print("4. Exit")
    c=mv.getch().decode().lower()
    if c=="1":
       emailVaildator()
    elif c=="2":
        mobileNumberVaildator()
    elif c=="3":
       perfectPasswordVaildator()
    elif c=="4":
       pass
    print("Do you want to continue..press 1 else any key") 
    c=mv.getch().decode().lower() 
    if c=="1":
        MainModule()

MainModule() 
