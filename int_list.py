number=[1,2,2,2,3,4,5,5,5]
search=int(input("Enter the number to count:"))
count = 0
for item in number:
    if item==search:
        count+=1
print(search,"appears",count,"times")