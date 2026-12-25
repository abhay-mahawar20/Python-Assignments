import os
n = None
while(True):
    os.system("cls")
    n = int(input("Enter a number -- "))
    if len(str(n))!=5:
        print("You entered wrong number.Please Re-Enter the number")
    else:
        break
s = temp = n
while(True):
    n = s
    s = 0
    while(n>0):
        s = s+(n%10)
        n = n//10
    if len(str(s)) == 1:
        break
print(f"Sum of {temp} digits are -- {s}")