def fibonacci(n):
    if n<=1:
        return n 
    else:
        return fibonacci(n-1)+(n-2)
    count=int(input("Enter number of terms:"))
    for i in range(count):
        print(fibonacci(i),end="")