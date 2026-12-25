import msvcrt as mv
import os 
s=input("Enter a String -- ")
def findCharacterPosition():
    # s="Deepika Sharma"
    t=s.upper()
    j=0
    disp=[]
    for i in t:
        if(ord(i)>=65 and ord(i)<=90):
            print(f"{s[j]} --- {ord(i)-64}")
        else:
            disp.append(i)
        j=j+1
    print(f"\n\nDiscard Letters of the String are -- {disp}")

def printAstrickOnCharacterPosition():
    # s="Deepika Sharma"
    t=s.upper()
    j=0
    disp=[]
    for i in t:
        if(ord(i)>=65 and ord(i)<=90):
            print(f"{s[j]} --- {ord(i)-64:^3} --> {' '*(ord(i)-65)}*")
        else:
            disp.append(i)
        j=j+1
    print(f"\n\nDiscard Letters of the String are -- {disp}")

def sumOfCharacterPosition():
    # s="Deepika Sharma"
    t=s.upper()
    j=0
    disp=[]
    sum=0
    for i in t:
        if(ord(i)>=65 and ord(i)<=90):
            print(f"{s[j]} --- {ord(i)-64:^3}")
            sum += (ord(i)-64)
        else:
            disp.append(i)
        j=j+1
    print(f"\n\nSum of each Letter Alphabatic Position are -- {sum}")
    print(f"\n\nDiscard Letters of the String are -- {disp}")

def countVowels():
    # s="Deepika Sharma"
    t=s.upper()
    print(f"String is -- {s}\n")
    vow = ['A','E','I','O','U']
    for i in vow:
        print(f"{i} --> {t.count(i)}")




def MainModule():
    os.system("cls")
    print("-----String Operations-----\n")
    print("1. Find Alphabetic Position.")
    print("2. Print Astrick Sign On Character Position. ")
    print("3. Print Sum Of Each Character Alphabetic Position.")
    print("4. Count All Vowels available in String.")

    c = mv.getch().decode().lower()

    if c == '1':
        findCharacterPosition()
    elif c == '2':
        printAstrickOnCharacterPosition()
    elif c == '3':
        sumOfCharacterPosition()
    elif c == '4':
        countVowels()

    print(f"\nDo you want to continue.. Press 1 else any key..")
    c = mv.getch().decode()
    if c == '1':
        MainModule()

MainModule() 