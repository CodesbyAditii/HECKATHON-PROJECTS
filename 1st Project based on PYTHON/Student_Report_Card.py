while True:
    print("\n STUDENT REPORT CARD ")
    #Taking Student details
    name=input("Enter Student Name:")
    roll_no=int(input("Enter Student Roll No.:"))
    student_class=int(input("Enter Class:"))
    #Taking marks of 5 subjects
    sub1=int(input("Enter marks of subject 1:"))
    sub2=int(input("Enter marks of subject 2:"))
    sub3=int(input("Enter marks of subject 3:"))
    sub4=int(input("Enter marks of subject 4:"))
    sub5=int(input("Enter marks of subject 5:"))
    #Calculating total and percentage
    total= (sub1+sub2+sub3+sub4+sub5)
    percentage= (total/500)*100
    #Grade Calculation
    if percentage>=90:
        grade= 'A+'
    elif percentage>=80:
        grade= 'A'
    elif percentage>=70:
        grade= 'B'
    elif percentage>=60:
        grade= 'C'
    elif percentage>=50:
        grade= 'D'
    else:
        grade= 'F'
    #Displaying Report Card
    print("Name:",name)
    print("Roll No.",roll_no)
    print("Class:", student_class)
    print("Total Marks:",total)
    print("Grade:", grade)
    #Asking if user wants to continue
    choice=input("Do you want to add?")
    if choice.lower() =='no':
        print("Program Ends")
        break