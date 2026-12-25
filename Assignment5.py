import os
import msvcrt

def Pattern1(N):
    os.system("cls")
    X=1
    print("Print Pattern 1\n")
    for i in range(1,N+1):
        X=i
        for j in range(1,N+1):
            print(f"{X} ",end="")
            X=X+1 if j<(N-i+1) else X-1
        print()

def Pattern2(N):
    os.system("cls")
    print("Print Pattern 2\n")
    for i in range(1,N+1):
        for j in range(1,i+1):
            print(f"{j} ",end="")
        print()

def Pattern3(N):
    os.system("cls")
    print("Print Pattern 3\n")
    for i in range(1,N+1):
        print(" "*(N-i),end="")
        for j in range(1,i+1):
            print(f"{j} ",end="")
        print()

def Pattern4(N):
    os.system("cls")
    print("Print Pattern 4\n")
    for i in range(1,N+1):
        X=1
        for j in range(1,N+N):
            print(f"{X} " if j<=i or j>= (N+N-i) else "  ",end="")
            X=X+1 if j<i else X-1 if j>=(N+N-i) else X
        print()

def Pattern5(N):
    os.system("cls")
    print("Print Pattern 5\n")
    X=N
    for i in range(1,N+N):
        for j in range (1,X+1):
            print(f"{j} ",end=" ")
        X=X-1 if i<N else X+1
        print()

def Pattern6(N):
    os.system("cls")
    print("Print Pattern 6\n")
    X=1
    S=N-1
    for i in range(1,N+N):
        print(" " * S,end="")
        for j in range(1,X+1):
            print(f"X ",end="")
        X=X+1 if i<N else X-1 
        S=S-1 if i<N else S+1
        print()


def Mainmenu():
    os.system("cls")
    print("Pattern Print Application\n")
    print("1. Print Pattern 1\n")
    print("2. Print Pattern 2\n")
    print("3. Print Pattern 3\n")
    print("4. Print Pattern 4\n")
    print("5. Print Pattern 5\n")
    print("6. Print Pattern 6\n")
    print("7. Exit")
    c=msvcrt.getch().decode()
    if c=="1":
        Pattern1(5)
    elif c=="2":
        Pattern2(5)
    elif c=="3":
        Pattern3(5) 
    elif c=="4":
        Pattern4(5) 
    elif c=="5":
        Pattern5(5)  
    elif c=="6":
        Pattern6(5) 
    elif c=="7":   
        pass
    print("\n\nDo you want to continue..press 1 else any key") 
    c=msvcrt.getch().decode() 
    if c=="1":
        Mainmenu()
Mainmenu() 
     
         