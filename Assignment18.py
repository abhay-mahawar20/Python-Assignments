print("Butterfly Pattern\n")
N = int(input("Enter a Limit for Print Butterfly --"))
for i in range(1, N+N):
    for j in range(1, N+N):
        print("X " if (i<=N and (j<=i or j>=(N+N-i))) or (i > N and (j<=(N-(i-N)) or j>= (N+(i-N)))) else "  ",end="")
    print()    