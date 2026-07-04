#Taking input from user and converting it to integer because ByDefault it takes it as a string

num1=int(input("Enter Number1:"))
num2=int(input("Enter Number2:"))

# Taking operator input (+,-,*,/)
operator=input("Enter Operator(+,-,*,/):")

#Addition
if operator=="+":
    print("result:", num1+num2)

#Subtraction
elif operator=="-":
    print("result:", num1-num2)

#Multiplication
elif operator=="*":
    print("result:",num1*num2)

#Division
elif operator=="/":
    # 'try block' helps us test code that may cause errors
    # If error happens, program won't crash and 'except block' runs
    try:       
        result=num1/num2
        print("result:",result)
    # It handles division by zero error
    except ZeroDivisionError:
        print("cannot devide by zero")

# If user enters invalid operator
else:
    print("operator not found")
