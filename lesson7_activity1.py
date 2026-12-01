# take input for the student that he can write the exam or not
medical_cause = input("did you have a medical cause (Y/N) " ).strip().upper()
if medical_cause == "Y" :
    print(" you are allowed ")

else :
    attendence = int(input("enter the attendenceof the student in percentage " ))

    if attendence >= 75 :
        print(" you are allowed ")    

    else :
        print("you are not allowed ")    
        
