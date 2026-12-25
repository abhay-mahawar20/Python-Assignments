s = "a classroom has 20 tables, 25 chairs, 2 blackboard, 3 duster"
t = s.split(" ")
sumN = 0
countWords = 0
for i in t:
    if i.isdigit() == True:
        sumN = sumN + int(i)
    else:
        countWords = countWords + 1

print(f"String is -- {s}")
print("Sum and Count Number and Words in String")
print(f"Sum of Numbers -- {sumN}")
print(f"Count Words -- {countWords}")