letters=['a','b','a','c','a','d']
search=input("Enter a charecter:")
count=0
for item in letters:
    if item==search:
        count+=1
print(search,"appears",count,"times")