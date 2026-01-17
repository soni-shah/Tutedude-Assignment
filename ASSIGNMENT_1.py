"""
Problem Statement: Write a Python program that does the following:
1.  Takes two numbers as input from the user.
2.  Performs the basic mathematical operations on these two numbers:
o	Addition
o	Subtraction
o	Multiplication
o	Division
"""
a = input("Enter your first number : ")
b = input("Enter your second number : ")
FirstNumber = float(a)
SecondNumber = float(b)

#Addition
Addition = FirstNumber + SecondNumber

#Subtraction
subtraction = FirstNumber - SecondNumber

#Multiplication
multiplication = FirstNumber*SecondNumber

#division
division = FirstNumber/SecondNumber

print("Addition : ", Addition)
print("subtraction : ",subtraction)
print("multiplication : ",multiplication)
print("division : ",division)

"""
Write a Python program that:
1.  Takes a user's first name and last name as input.
2.  Concatenates the first name and last name into a full name.
3.  Prints a personalized greeting message using the full name

"""
Firstname = input("Enter your first name : ")
secondName = input("Enter your last name : ")
print("Hello, ", Firstname," ",secondName, "! welcome to the python program. ")