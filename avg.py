def average(a):
    total=sum(a)
    n=len(a)
    avg=total/n
    return avg




marks=[]
for i in range(5):
    m=float(input("Enter marks : "))
    marks.append(m)
avg=average(marks)
print("Average marks is ",avg)