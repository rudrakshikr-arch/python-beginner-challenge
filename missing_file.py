try:
    f = open("Hi.txt", "r")
    data = f.read()
    f.close()

    if data == "":
        print("File is empty")
    else:
        print(data)

except FileNotFoundError:
    print("File does not exist")