def prime(a):
    if a<=1:
        return 0
    count=1
    for i in range(2,a):
        if a%i==0:
            count=0
            break
    return count
    
x=int(input("Enter a number : "))
isprime=prime(x)

if isprime:
    print("Prime number")
else:
    print("Not a prime number")
