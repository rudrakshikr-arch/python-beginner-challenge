def add(x,y):
    return (x+y)
def subtract(x,y):
    return (x-y)
def product(x,y):
    return (x*y)
def quotient(x,y):
    return (x/y)
a=float(input("Enter first number = "))
ch=input("choose +,-,*,/ = ")
b=float(input("Enter second number = "))

if ch=='+':
    print(add(a,b))
elif ch=='-':
    print(subtract(a,b))
elif ch=='*':
    print(product(a,b))
elif ch=='/':
    if b!=0:
        print(quotient(a,b))
    else:
        print("cannot divide by zero")
else:
    print("Invalid operator")
