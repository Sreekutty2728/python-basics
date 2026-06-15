txt=input("Enter a string:")
reverse_txt="" 
for x in txt:
    reverse_txt= x+reverse_txt
if txt==reverse_txt:
    print("it is palindrome")
else:
    print("it is not a palindrome")