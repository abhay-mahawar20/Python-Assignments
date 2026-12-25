N = int(input("Enter the size of N: "))
print("\nSwastik Pattern\n\n")
for i in range(1,N+N):
    for j in range(1,N+N):
        print(f"X" if (i==N or j==N or (i==1 and j>=N)or (i==N+N-1 and j<=N) or (j==1 and i<=N) or (j==N+N-1 and i>=N )or ((i==((N//2)+1) or i==((N//2)+N)) and (j==((N//2)+1) or j==((N//2) +N)))) else" ", end=" ")
    print("")