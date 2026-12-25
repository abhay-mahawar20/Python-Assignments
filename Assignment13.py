import msvcrt as mv
import os 
def findDuplicate():
    l=[7,2,10,4,5,4,1,8,3,2]
    t=l
    os.system("cls")
    print(f"Find Duplicate Element -- \n")
    print(f"Original List Element -- {l} \n")
    cDup=0
    t1=[]
    print("Duplicate Elements are -- ", end="")
    for i in l:
        if l.count(i) !=1 and t1.count(i)==0:
            print(i, end =" ")
            t1.append(i)



def findMissingElements():
    l=[1,2,4,5,7,9,10,11,12,14,15]
    t=l
    os.system("cls")
    print(f"Find Missing Element -- \n")
    print(f"Original List Element -- {l} \n")
    l=list(set(sorted(l)))
    print(f"Original List Elements After Fliterning  -- {l}\n")
    t1=l[0]
    i=0
    out=[]
    while(i<len(l)):
        if l[i]!=t1:
            out.append(t1)
            i=i-1
        t1=t1+1
        i=i+1
    print(f"Missing Numbers in List are -- {out}\n")



def ShowAscDesc():
    l=[7,2,10,4,5,4,1,8,3,2]
    t=l
    os.system("cls")
    print(f"Find List Element in Ascending And Descending Order -- \n")
    print(f"Original List Element -- {l} \n")
    l=list(sorted(l))
    print(f"List Elements in Ascending Order  -- {l}\n")
    l=l[::-1]
    print(f"List Elements in Descending Order  -- {l}\n")


def rotateListByK():
    l=[1,2,3,4,5,6,7,8,9,10]
    K=3
    os.system("cls")
    print(f"Rotate List By K Position -- \n")
    print(f"Original List Element -- {l} \n")
    print(f"Value of K  -- {K}\n")
    for i in range(1,K+1):
        t1=l[0]
        l.pop(0)
        l.append(t1)
    print(f"After Rotation List Elements are  -- {l}\n")


def MainModule():
    os.system("cls")
    print("-----List Operations-----\n")
    print("a. Find Duplicate Elements")
    print("b. Find All Missing Elements")
    print("c. Sort List In Ascending And Descending Order")
    print("d. Rotate List By K Position")
    c = mv.getch().decode().lower()

    if c == 'a':
        findDuplicate()
    elif c == 'b':
        findMissingElements()
    elif c == 'c':
        ShowAscDesc()
    elif c == 'd':
        rotateListByK()
    
    print(f"\nDo you want to continue.. Press 1 else any key..")
    c = mv.getch().decode()
    if c == '1':
        MainModule()



MainModule()        










