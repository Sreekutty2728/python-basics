fruits=["apple","banana","apple","orange","apple"]
search=input("Enter the fruit name:")
count=0
for item in fruits:
    if item == search:
        count+=1
print(search,"appears",count,"times")