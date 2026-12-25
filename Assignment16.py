import msvcrt as mv
import os
Filename = "SCP.xls"
def adddata():
    os.system("cls")
    print(f"Add Record Module \n")
    st = input("Enter State Name -- ")
    ct = input("Enter City Name -- ")
    pc = input("Enter Pin Code -- ")
    fp = open(Filename,"a+")
    data = st + "\t" + ct + "\t" + pc + "\n"
    fp.write(data)
    print(f"Data Successfully inserted... ")
    fp.close()
    
def showstatecitypincode():
    os.system("cls")
    print(f"Show Record Module \n")
    fp = open(Filename,"r+")
    print(f"{'State' :<30} {'City' :<30} {'Pincode' :<15}")
    print(f"{'-' * 80 }")
    for i in fp:
        i = i.split("\t")
        i[2] = i[2].split("\n")
        print(f"{i[0] :<30} {i[1] :<30} { i[2][0] :<15}")
    fp.close()


def Showdistinctdata():
    os.system("cls")
    print(f"Show Distinct State Module \n")
    fp = open(Filename,"r+")
    print(f"{'State' :<15}")
    print(f"{'-' * 15 }")
    t = list()
    for i in fp:
        i = i.split("\t")
        if t.count(i[0]):
            continue
        t.append(i[0])
    for i in t:
        print(i)
    fp.close()

def searchdatabypincode():
    os.system("cls")
    print(f"Search Data By Pincode Module \n")
    pc = input("Enter Pincode for Search Record -- ")
    fp = open(Filename,"r+")
    print(f"{'State' :<30} {'City' :<30} {'Pincode' :<15}")
    print(f"{'-' * 80 }")
    for i in fp:
        i = i.split("\t")
        i[2] = i[2].split("\n")
        if(i[2][0] == pc):
            print(f"{i[0] :<30} {i[1] :<30} { i[2][0] :<15}")
            c = True
            break
    fp.close()
    if c == False:
        print("No Record Found  \n")

def searchdatabycity():
    os.system("cls")
    print(f"Search data by city Module")
    ct = input("Enter City for searching -- ")
    fp = open(Filename,"r+")
    print(f"{'State' :<30} {'City' :<30} {'Pincode' :<15}")
    print(f"{'-' * 80 }")
    for i in fp:
        i = i.split("\t")
        i[2] = i[2].split("\n")
        if(i[1]== ct):
            print(f"{i[0] :<30} {i[1] :<30} { i[2][0] :<15}")
            c = True
            break
    fp.close()
    if c == False:
        print("No Record Found  \n")

def MainModule():
    os.system("cls")
    print("CRUD Operation Using File Handling")
    print(f"1. Add State City and Pin Code Data")
    print(f"2. Show State City and Pin Code Data")
    print(f"3. Show Distinct State Names")
    print(f"4. Data Search By Pin Code")
    print(f"5. Data Search By City") 
    print(f"6. Exit") 
    c = mv.getch().decode().lower()
    if c == '1':
        adddata()
    elif c == '2':
        showstatecitypincode()
    elif c == '3':
        Showdistinctdata()
    elif c == '4':
        searchdatabypincode()
    elif c == '5':
        searchdatabycity()
    elif c == '6':
        pass

    print(f"\n Do you want to Continue -- press 1 else any key ---")
    c = mv.getch().decode().lower()
    if c == '1':
        MainModule()
MainModule()        

