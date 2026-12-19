marks=float(input("Enter your marks = "))
if marks>100 or marks<0:
    print("Invalid marks") 
elif marks<=100 and marks>=90:
    print("A grade")
elif marks<=89 and marks>=80:
    print("B grade")
elif marks<=79 and marks>=70:
    print("C grade")
elif marks<=69 and marks>=60:
    print("D grade")
else:
    print("F grade")