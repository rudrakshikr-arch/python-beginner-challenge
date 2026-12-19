marks=[]
for i in range(5):
    m=float(input("Enter marks : "))
    marks.append(m)

total=sum(marks)
highest=max(marks)
lowest=min(marks)
avg=total/5

print("Total marks = ",total)
print("avg marks = ",avg)
print("Highest marks = ",highest)
print("Lowest marks = ",lowest)