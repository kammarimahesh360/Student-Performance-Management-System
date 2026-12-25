# STUDENT PERFORMANCE MANAGEMENT SYSTEM

# Student details using dictionary
students = {
    "Mahesh": {
         "Subjects": ["Python", "Java", "SQL", "Power BI", "Excel"],
         "marks": [85, 89, 67, 90, 88]
    },
    "DEVA": {
        "Subjects": ["Python", "Java", "SQL", "Power BI", "Excel"],
        "marks": [90, 56, 67, 87, 82]
        
    },
    "Abhi": {
         "Subjects": ["Python", "Java", "SQL", "Power BI", "Excel"],
         "marks": [82, 90, 67, 71, 70]
    },
    "Bharath": {
         "Subjects": ["Python", "Java", "SQL", "Power BI", "Excel"],
         "marks": [80, 67, 98, 63, 98]
    },
    "Lali": {
         "Subjects": ["Python", "Java", "SQL", "Power BI", "Excel"],
         "marks": [80, 67, 92, 80, 70]
    },
    "Mahitha": {
         "Subjects": ["Python", "Java", "SQL", "Power BI", "Excel"],
         "marks": [80, 78, 80, 91, 90]
    },
    "Pallavi": {
         "Subjects": ["Python", "Java", "SQL", "Power BI", "Excel"],
         "marks": [35, 20, 56, 70, 89]
    },
    
}

#Function to Calculate and display student result
def display_result(student_name):
    
    marks = students[student_name]['marks']
    Subjects = students[student_name]['Subjects']
    
    total = 0
    
    for mark in marks:
        total = total + mark
        
    average = total / len(marks)
    
    #Pass or Fail condition
    if min(marks) >= 35:
        status = True
        result = "PASS"
        
    else:
        status = False
        result = "FAIL"
        
    #Grade Calculation
    if status == False:
        grade ="F"
    elif average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"
        
    # Display report
    print("STUDENT PERFORMANCE REPORT")
    print("______________________________")
    print("Student Name:", student_name)
    print("______________________________")
    
    for i in range(len(Subjects)):
        print(Subjects[i], ":", marks[i])
        
    print("------------------------------")
    print("Total Marks:", total)
    print("Average Marks:", round(average, 2))
    print("Grade:", grade)
    print("Result:", result)
    print("------------------------------")
    
    
# While loop to search multiple students
while True:
    
    name = input("Enter Student Name: ")
    
    if name in students:
        display_result(name)
    else:
        print("Student not found. Please try again.")
        
    choice = input("Do you want to check another student? (Yes/No): ")
    
    if choice == "no":
        print("Thank you for using Student Performance Management System!")
        break