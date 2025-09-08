student_mark = {"Rohit":90, "Rohan":87,"Ram":98,
 "Roshni":78,"Gayatri":94,"Shristi":70} 
student_name = input("Enter the student's namne")
if student_name in student_mark:
        print(f"{student_name}'s mark: {student_mark[student_name]}")
else:
        print(f"student {student_name} not found in the record.")