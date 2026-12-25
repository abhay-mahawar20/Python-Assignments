l=[1,5,0,4,5,0,-1,0,7,-1]
N=10
# N=(int(input("Enter size of list -- ")))
# l=[]
for i in range(N):
    # l.append(int(input("Enter Element -- ")))
    print("Original List Element -- \n")
    print(l)
for i in range(0,len(l)):
    if l[i] == 0:
        t=l[i]
        for j in range(i,len(l)-1):
            l[j]=l[j+1]
        l[len(l)-1]=t
print("\nAfter Shifting Zeros to end , Elements are -- \n")
print(l)