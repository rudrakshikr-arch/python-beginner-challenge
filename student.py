name = input("Enter student name: ")
marks = input("Enter marks: ")

f = open("student.txt", "w")
f.write(name + "\n")
f.write(marks)
f.close()

f = open("student.txt", "r")
data = f.read()
print(data)
f.close()