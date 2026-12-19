def largest(x,y,z):
    if(x>=y and x>=z):
        return x
    elif(y>=x and y>=z):
        return y
    else:
        return z


a=int(input("Enter first number : "))
b=int(input("Enter second number : "))
c=int(input("Enter third number : "))

largest_number=largest(a,b,c)
print("The largest number among the three is : ",largest_number)

