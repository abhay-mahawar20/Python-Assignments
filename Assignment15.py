import msvcrt as mv 
import os 
import sys

FILENAME = "student.xls"

def insertModule():
    os.system("cls")
    print("Insert Module Called")
    sid = input("Student ID ---")
    sname = input("Student_Name--")
    sclas = input("Student_class--")
    scity = input("Student_City--")
    semail = input("Student_Email--")
    fp = open(FILENAME,"a+")
    st = sid + "\t" + sname + "\t" + sclas + "\t" + scity + "\t" + semail + "\n"
    fp.write(st)
    print("Data Insert Successfully")
    fp.close()

def readModule():
    os.system("cls")
    print("Reading Module Called-- \n")
    if os.path.exists(FILENAME) == False:
        print(f"\nNo File Exists\n")
        return
    fp = open(FILENAME , "r")
    print("-"*100)
    print(f"{'Student ID':^10}  {'Student Name':<25}    {'Class':^15}    {'City':^20}  {'Email':^20}")
    print("-"*100)
    for i in fp:
        i = i.split("\t")
        i[4] = str(i[4]).split("\n")[0]
        print(f"{i[0]:^10}  {i[1]:<25}    {i[2]:^15}    {i[3]:^20}  {i[4]:<20}")
        print("-"*100)

    fp.close()
   
def searchModule():
    os.system("cls")
    print(f"Search Module Called -- \n")
    if os.path.exists(FILENAME) == False:
        print(f"\n No file Exists\n")
        return

    data = input("Enter Student for search --")
    fp = open(FILENAME , "r")
    print("-"*100)
    print(f"{'Student ID':^10}  {'Student Name':<25}    {'Class':^15}    {'City':^20}  {'Email':^20}")
    print("-"*100)
    fs = False
    for i in fp:
        i = i.split("\t")
        i[4] = str(i[4]).split("\n")[0]
        if i[0] == data:
            print(f"{i[0]:^10}  {i[1]:<25}    {i[2]:^15}    {i[3]:^20}  {i[4]:<20}")
            print("-"*100)
            fs = True
            print("Data Find Successfully")
    fp.close()
    if fs == False:
        print(f"\nNo Data Found..\n")

def MainModule():
    os.system("cls")
    print("CRUD Operation Using File Handling")
    print(f"1.Insert Operation")
    print(f"2.Show Operation")
    print(f"3.Search Operation")
    print(f"4.Exit")
    c = mv.getch().decode().lower()
    if c == '1':
        insertModule()
    elif c == '2':
        readModule()
    elif c == '3':
        searchModule()
    elif c == '4':
        pass

    print(f"\nDo you want to continue.. Press 1 else any key..")
    c = mv.getch().decode()
    if c == '1':
        MainModule()

MainModule()   