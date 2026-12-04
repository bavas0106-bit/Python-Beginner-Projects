Project Creator: BHAVANITHA.S

Simple Python Calculator
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = input("Choose an operation: ")

if choice == "1":
    print("Answer:", num1 + num2)

elif choice == "2":
    print("Answer:", num1 - num2)

elif choice == "3":
    print("Answer:", num1 * num2)

elif choice == "4":
    if num2 != 0:
        print("Answer:", num1 / num2)
    else:
        print("Cannot divide by zero"
else:
    print("Invalid choice")


Output

Enter first number: 20
Enter second number: 10
1. Addition
2. Subtraction
3. Multiplication
4. Division
Choose an operation: 1
Answer: 30.0


