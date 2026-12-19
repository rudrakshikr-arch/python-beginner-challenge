a=[]
ch=input("Enter a word : ")
for i in ch:
    if i not in a:
     count=0
     for j in ch:
        if(j==i):
            count=count+1
     print(i,":",count)
     a.append(i)
