import msvcrt as mv
stud_detail = {
    1: {"ID":101, "Name":"Deepika Sharma", "Class":"BCA", "Python":75, "Computer Graphics":66, "AI":76, "IOT":49},
    2: {"ID":102, "Name":"Dhruvi Khandelwal", "Class":"BCA", "Python":55, "Computer Graphics":66, "AI":49, "IOT":66}
}
def showDetail(stud_detail):
    print(f"Show Student Detail Module")
    print("-"*40)
    for i in stud_detail:
        print(f"{stud_detail[i]['ID']} {stud_detail[i]['Name']} {stud_detail[i]['Class']} {stud_detail[i]['Python']} {stud_detail[i]['Computer Graphics']} {stud_detail[i]['AI']} {stud_detail[i]['IOT']}")
        print("-"*40)   

def showDetailWithMore(stud_detail):
    print(f"Show all details with percentage, total and division")
    print("-"*40)
    TOT = PER = 0
    for i in stud_detail:
        TOT = stud_detail[i]['Python'] + stud_detail[i]['Computer Graphics'] + stud_detail[i]['AI'] + stud_detail[i]['IOT']
        PER = TOT/400*100
        DIV = "FIRST DIV" if PER >=60 else "SECOND DIV" if PER >=48 else "THIRD DIV" if PER >=36 else "FAIL"
        print(f"{stud_detail[i]['ID']} {stud_detail[i]['Name']} {stud_detail[i]['Class']} {stud_detail[i]['Python']} {stud_detail[i]['Computer Graphics']} {stud_detail[i]['AI']} {stud_detail[i]['IOT']}")
        print("-"*40)

def showIndividual(stud_detail):
    print(f"Show Individual Student Detail Module")
    var = input("Enter Student ID for Print Detail -- ")
    found = False 
    print("-"*40)
    if stud_detail[i]['ID'] == int(var):
        DIV = "FIRST DIV" if PER >=60 else "SECOND DIV" if PER >=48 else "THIRD DIV" if PER >=36 else "FAIL"
        print(f"{stud_detail[i]['ID']} {stud_detail[i]['Name']} {stud_detail[i]['Class']} {stud_detail[i]['Python']} {stud_detail[i]['Computer Graphics']} {stud_detail[i]['AI']} {stud_detail[i]['IOT']}")
        print("-"*40)
        found = True
    if found == False:
        print("\n Data Not Found\n")

def showClassWise(stud_detail):
    print(f"Show Class Wise Student Detail Module")
    var = input("Enter Student ID for Print Detail -- ")
    print("-"*40)
    found = False
    TOT = PER = 0
    for i in stud_detail:
        if stud_detail[i]['Class'] == var:
            TOT = stud_detail[i]['Python'] + stud_detail[i]['Computer Graphics'] + stud_detail[i]['AI'] + stud_detail[i]['IOT']
            PER = TOT/400*100
            DIV = "FIRST DIV" if PER >=60 else "SECOND DIV" if PER >=48 else "THIRD DIV" if PER >=36 else "FAIL"
            print(f"{stud_detail[i]['ID']} {stud_detail[i]['Name']} {stud_detail[i]['Class']} {stud_detail[i]['Python']} {stud_detail[i]['Computer Graphics']} {stud_detail[i]['AI']} {stud_detail[i]['IOT']}")
            print("-"*40)
            found = True
        if found == False:
            print("\n Data Not Found\n")

def Mainmenu():
    import os
    os.system("cls")
    print("Dictionary Operators -- \n")
    print("1.Show all Detail of Student\n")
    print("2.Show all details with percentage, total and division\n")
    print("3.Show Individual Student Detail\n")
    print("4.Show Class Wise Student Detail\n")
    c=mv.getch().decode()
    if c=="1":
       showDetail(stud_detail)
    elif c=="2":
        showDetailWithMore(stud_detail)
    elif c=="3":
        showIndividual(stud_detail)
    elif c=="4":
        showClassWise(stud_detail)
    print("\n\nDo you want to continue..press 1 else any key") 
    c=mv.getch().decode() 
    if c=="1":
        Mainmenu()

Mainmenu() 

