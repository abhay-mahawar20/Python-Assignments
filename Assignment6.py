import os
import msvcrt

def Pattern1(N):
    os.system("cls")
    print("Print Pattern 1\n")
    N=(int(input("Enter size of list -- ")))
    l=[]
    s = []
    for i in range(N):
        l.append(int(input("Enter Element -- ")))
        s.append(0)
    # l=[5,7,3,2,1]
    print(l)
    print("-"*(len(l)*3))
    m=max(l)
    for i in range(1,m+1):
        for j in range(0,len(l)):
            print(" " + str(i) if i<=l[j] else "  ",end=" ")
            s[j]=s[j]+i if i<=l[j] else s[j]
        print()
    print("-"*(len(l)*3))
    print(s)


def Pattern2(N):
    os.system("cls")
    print("Print Pattern 2\n")
    l=[1,2,4,5,3,6]
    print(l)
    m=max(l)
    print("-"*(len(l)*3))
    for i in range(1,m+1):
        for j in range(0,len(l)):
            print("X" if i >(m-l[j]) else " ", end=" ")
        print()

def Mainmenu():
    os.system("cls")
    print("Pattern Print Application\n")
    print("1. Print Pattern 1\n")
    print("2. Print Pattern 2\n")
    print("3. Exit")
    c=msvcrt.getch().decode()
    if c=="1":
        Pattern1(5)
    elif c=="2":
        Pattern2(5)
    elif c=="3":   
        pass
    print("\n\nDo you want to continue..press 1 else any key") 
    c=msvcrt.getch().decode() 
    if c=="1":
        Mainmenu()
Mainmenu() 
