import os
import msvcrt
def primeNumber():
    os.system("cls")
    print("--PRIME NUMBER CALCULATOR--")
    n = int(input("Enter a Number--"))
    c=0
    i=2
    while(i<=n):
        if n%i == 0:
            c = c+1
        i = i+1
    if c == 1:
        print(f"\n Number {n} is Prime Number\n" )
    else:
        print(f"\n Number {n} is Not Prime Number\n")


def perfectNumber():
    os.system("cls")
    print("--PERFECT NUMBER CALCULATOR--")
    n = int(input("Enter a Number--"))
    c=0
    i=1
    while(i<=(n//2)):
        if n%i == 0:
            c = c+i
        i = i+1
    if c == n:
        print(f"\n Number {n} is Perfect Number\n" )
    else:
        print(f"\n Number {n} is Not Perfect Number\n")


def armstrongNumber():
    os.system("cls")
    print("--ARMSRONG NUMBER CALCULATOR--")
    n = int(input("Enter a Number--"))
    c=0
    tmp=n
    while(n>0):
        c = c+((n%10)**(len(str(tmp))))
        n = n//10
    if c == tmp:
        print(f"\n Number {tmp} is Armstrong Number\n" )
    else:
        print(f"\n Number {tmp} is Not Armstrong Number\n")


def palindromeNumber():
    os.system("cls")    
    print("Palindrome Number Calculator --")
    n=int(input("Enter Your Number--"))
    print(f"\nNumber {n} is Palindrome\n " if str(n) == (str(n)[::-1])else "\nNumber {n} is Not Palindome")

def MainModule():
    os.system("cls")
    print("Number Calculator -- ")
    print("1.Prime Number")
    print("2.Perfect Number")
    print("3.Armstrong Number")
    print("4.Palindrome Number")
    print("5.Exit")
    print("Enter Your Choice..")
    c = msvcrt.getch().decode()
    if c == "1":
        primeNumber()
    elif c == "2":
        perfectNumber()
    elif c == "3":
        armstrongNumber()
    elif c == "4":
        palindromeNumber()
    elif c == "5":
        pass
    print("\nDo You Want to Continue..Press 1 Else Any Key")
    c = msvcrt.getch().decode()
    if(c == "1"):
        MainModule()
MainModule()
