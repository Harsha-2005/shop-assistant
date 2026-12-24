def factorial(n):
    if n<=0:
        return 1

    return n*factorial(n-1)

n=int(input("Enter the Number: "))
print(f"Factorial of a number is : {factorial(n)}")