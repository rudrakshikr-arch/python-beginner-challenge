try:
   num=int(input("Enter a number: "))
   print("The number is : ",num)
except ValueError:
   print("Invalid Input! Please enter a valid number.")