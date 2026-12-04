Project Creator: BHAVANITHA.S

Student Mark Calculator
name = input("Enter student name: ")

mark1 = int(input("Enter English mark: "))
mark2 = int(input("Enter Maths mark: "))
mark3 = int(input("Enter Computer mark: "))
mark4 = int(input("Enter Science mark: "))
mark5 = int(input("Enter Tamil mark: "))

total = mark1 + mark2 + mark3 + mark4 + mark5

average = total / 5

print("\nStudent Name:", name)
print("Total Marks:", total)
print("Average:", average)

if all(0 <= mark <= 100 for mark in [mark1, mark2, mark3, mark4, mark5]):
    if all(mark >= 35 for mark in [mark1, mark2, mark3, mark4, mark5]):
        print("Result: PASS")
    else:
        print("Result: FAIL")
else:
    print("Invalid marks! Enter marks between 0 and 100.")

Output
Enter student name: Bhavanitha S
Enter English mark: 80
Enter Maths mark: 75
Enter Computer mark: 90
Enter Science mark: 85
Enter Tamil mark: 70

Student Name: Bhavanitha S
Total Marks: 400
Average: 80.0
Result: PASS
