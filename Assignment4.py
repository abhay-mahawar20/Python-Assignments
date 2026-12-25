import msvcrt as mv
import os
str=(input("Enter a String -- "))


def showString(str):
    os.system("cls")
    print("Show Original String Module -- \n\n")
    print(f"String is -- {str}\n")

def upperCase(str):
    os.system("cls")
    print("\n Convert all data into uppercase")
    print(f"\nString is -- {str} \n")
    print("After Conversion into UpperCase --\n")
    print(f"String is -- {str.upper()}")


def lowerCase(str):
    os.system("cls")
    print("\n Convert all data into lowercase")
    print(f"\nString is -- {str} \n")
    print("After Conversion into lowerCase --\n")
    print(f"String is -- {str.lower()}")

def convertFirstUpper(str):
    os.system("cls")
    print("\n Convert First Letter into Uppercase")
    print(f"\nString is -- {str} \n")
    print("After Conversion into First Letter Upper --\n")
    s = list(str.lower())
    s[0] = s[0].upper()
    s = "".join(s)
    print(f"String is -- {s}")

def convertFirstLetterofEachUpper(str):
    os.system("cls")
    print("\n Convert First Letter of Each word into Uppercase")
    print(f"\nString is -- {str} \n")
    print("After Conversion into First Letter of each word into Upper --\n")
    s = list(str)
    for i in range(len(s)):
        if i == 0 or s[i-1] == ' ':
            s[i] = s[i].upper()
    s = "".join(s)
    print(f"String is -- {s}")

def convertLastLetterofEachUpper(str):
    os.system("cls")
    print("\n Convert Last Letter of Each word into Uppercase")
    print(f"\nString is -- {str} \n")
    print("After Conversion into Last Letter of each word into Upper --\n")
    s = list(str)
    for i in range(len(s)):
        if i == len(s)-1 or s[i+1] == ' ':
            s[i] = s[i].upper()
    s = "".join(s)
    print(f"String is -- {s}")  
    
def convertToggleCase(str):
    os.system("cls")
    print("\n Convert into Toggle Case")
    print(f"\nString is -- {str} \n")
    print("After Conversion into Toggle Case --\n")
    s = list(str)
    for i in range(len(s)):
        if ord(s[i]) >= 65 and ord(s[i]) <= 90:
            s[i] = s[i].lower()
        else:
            s[i] = s[i].upper()
    s = "".join(s)
    print(f"String is -- {s}")

def FindMaxMinLength(str):
    os.system("cls")
    print("\n Find Max and Min Length of Words")
    print(f"\nString is -- {str} \n")
    print("Print Max and MIN Length of words in string --\n")
    s=str.split(" ")
    mi= mx = len(s[0])
    for i in s:
        if len(i) > mx:
            mx=len(i)
        if len(i) < mi:
            mi=len(i)
    print(f"Max Length is -- {mx}")
    print(f"Min Length is -- {mi}")    
    

def FindNumOfWords(str):
    os.system("cls")
    print("\n Find Length of Words")
    print(f"\nString is -- {str} \n")
    print("Print Length of words in string --\n")
    l = str.count(" ")+ 1
    
    print(f"Number of words in string is -- {l}")      

def MainModule():
    os.system("cls")
    print("-----String Operations-----\n")
    print("s. Show Original")
    print("a. Convert all data into uppercase")
    print("b. Convert all data into lowercase")
    print("c. Convert first letter into upper case")
    print("d. Convert first letter of each word into capital letter")
    print("e. Convert last letter of each word into capital letter")
    print("f. Convert into toggle case")
    print("g. Print max and min length ")
    print("h. Find number of words from string ")
    print("Choose Any One of Them...")
    c = mv.getch().decode().lower()
    
    if c == 'a':
        upperCase(str)
    elif c == 'b':
        lowerCase(str)
    elif c == 's':
        showString(str)
    elif c == 'c':
        convertFirstUpper(str)
    elif c == 'd':
        convertFirstLetterofEachUpper(str)
    elif c == 'e':
        convertLastLetterofEachUpper(str)
    elif c == 'f':
        convertToggleCase(str)
    elif c == 'g':
        FindMaxMinLength(str)
    elif c == 'h':
        FindNumOfWords(str)


    print("Do you want to continue.. Press 1 else any key..")
    c = mv.getch().decode()
    if c == '1':
        MainModule()

MainModule()        