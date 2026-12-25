
# l=[1,2,3,4,5,6,7,8,9,10]
# k=4
l=[]
N=(int(input("Enter size of list -- ")))
for i in range(N):
    l.append(int(input("Enter Element -- ")))
print("Original List -- \n")
print(l)

k=(input("Enter K position -- "))
for i in range(1,k+1):
    t=l[0]
    for j in range(0,len(l)-1):
        l[j]=l[j+1]
    l[len(l)-1]=t
print("After reverse K elements in reverse order list is -- \n")
print(l)