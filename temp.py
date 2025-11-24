print(" simple calculator")
print("1. Add")
print("2. substract")
print("3. multiply")
print("4. divided")
print("5. percentage")
 
choice = input("choose option(1 to 5):")


num1= float(input("Enter first number:"))
num2= float(input("Enter second number:"))


if choice== "1":
    result = num1 + num2
    print("Result:", result)
    
elif choice =="2":
    result= num1 - num2
    print("result:", result)
    
elif choice == "3":
    result = num1 * num2
    print("result:", result)

elif choice =="4":
    result= num1/num2
    
elif choice =="5":
    result= num1 % num2
 
else:
    print("Invalid choice")

    
    
    
