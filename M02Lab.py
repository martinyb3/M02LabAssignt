deans_list = 3.5
honor_roll = 3.25
quit = "ZZZ"

while True:
    last_name = input("What is your last name? ").lower().upper()
    if last_name == quit:
        print("Search has ended.")
        break
    
    first_name = input("What is your first name? ")
    
    student_gpa = (float(input("What is your GPA? ")))


    if student_gpa >= deans_list:
        print("Congratulations! You've made the Dean's List!")
        break
    elif student_gpa >= honor_roll < deans_list:
        print("Congratulations! You've made the Honor Roll!")
        
    
 
    



    
# for gpa in student_gpa:
#     if student_gpa > 3.5:
#         print("Congratulations! You've made the Dean's List!")


