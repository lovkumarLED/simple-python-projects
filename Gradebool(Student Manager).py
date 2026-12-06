student_data = {}

list_of_ids = [] # this list will store all the student ids to ensure uniqueness

subjects = {"Math": 100, "Science": 100, "English": 100, "S.S.T": 100, "Computer": 100} # this dictionary will store the subjects and their maximum marks

def clean_input(prompt): # this will ensure that the input is clean
    value = input(prompt).strip()
    return value

def add_subjects(): # this function will add students and their grads to the student_data
    
    new_subjects = ["Art", "Sports", "Music", "G.K", "Moral Science"]
    print("++++++++++++Add subjects and their maximum marks++++++++++++")
    
    while True:
        subject_name = check_string(f"Enter the subject name: you only can add these subjects {", ".join(new_subjects)}: ").capitalize()
        print("______________________________")
        
        if subject_name in subjects:
            print("This subject already exists. Please enter a unique subject.")
            print("______________________________")
            continue
        
        elif subject_name not in new_subjects:
            print(f"Invalid subject. Please enter a valid subject. {", ".join(new_subjects)} are the only subjects that can be added.")
            print("______________________________")
            continue
        
        add_marks = check_float("Enter the maximum marks for this subject: ", min=0.0, max=100.0)
        
        subjects[subject_name] = add_marks
        
        new_subjects.remove(subject_name)
        
        if len(new_subjects) == 0:
                print("All possible subjects have been added.")
                print("______________________________")
                break
            
        print("Subject added successfully.")
        print("______________________________")
        
        choice = check_choice("Do you want to add more subjects? (yes/no): ", ["yes", "no"])
        
        if choice == "yes":
            continue
        else:
            print("finished adding subjects.")
            print("______________________________")
            break
        
def check_name():# this function will check if the name is valid
    while True:
        
        print("______Student Manager_______")
        name= clean_input("Enter the student's name: ").capitalize()
        
        if name.replace(" ", "").isalpha() and name != "":
            return name
        else:
            print("Invalid input. Please enter a valid name.")
            print("______________________________")
            
def check_choice(prompt, choices):
    while True:
        choice = check_string(prompt).lower()
        
        if choice in choices:
            return choice
        else:
            print(f"Invalid input. please enter one of the following: {', '.join(choices)}.")
            print("______________________________")

def check_string(prompt): # this function will check if the input is a string
    while True:
        string = clean_input(prompt)
        
        if string.replace(" ", "").isalpha() and string != "":
            return string
        else:
            print("Invalid input. Please enter a valid string.")
            print("______________________________")
    

def check_float(prompt, min , max ): # this function will check if the input is a float
    while True:
        
        try:
            number = float(input(prompt))
            
            if min <= number <= max:
                return number
            else:
                print(f"Invalid input. Please enter a number between {min} and {max}.")
                print("______________________________")
                continue
            
        except ValueError:
            print(f"Invalid input. Please enter a number between {min} and {max}.")
            print("______________________________")

def check_int(prompt, min = None, max = None ): # this function will check if the input is an integer
    while True:
        
        try:
            number = int(input(prompt))
            
            if (min is not None and number < min) or (max is not None and number > max):
                print(f"Invalid input. Please enter a number between {min} and {max}.")
                print("______________________________")
                continue
            return number
        
        except ValueError:
            print(f"Invalid input. Please enter valid numbers not strings.")
            print("______________________________")

def check_empty_dic(): # this function will check if the dictionary is empty
    
    if student_data == {}:
        print("No student data available.")
        print("______________________________")
        return True
    
    else:
        return False
    
def found_id(id): # this function will check if the id is in id list
    
    if id not in list_of_ids:
        print("Student ID not found.")
        print("______________________________")
        return True
    
    else:
        return False

def grads(value, max_marks): # this function will calculate the grade for subjects
    
    if value >= 90/100 * max_marks:
        return "A+"
    
    elif value >= 80/100 * max_marks:
        return "A"
    
    elif value >= 70/100 * max_marks:
        return "B+"
    
    elif value >= 60/100 * max_marks:
        return "B"
    
    elif value >= 50/100 * max_marks:
        return "C+"
    
    elif value >= 40/100 * max_marks:
        return "C"
    
    elif value >= 35/100 * max_marks:
        return "D"
    else:
        return "F"
    
def pass_fail(value, max_marks): # this function will the result of sudents in each subject
    
    if value >= 35/100 * max_marks:
        return "Pass"
    else:
        return "Fail"
    
def add_student_id(): # this function will check if the student id is unique and also check if it is a 4 digit number
    
    student_id = check_int("Enter the student's ID (max - 4 digits): ", min = 0000, max = 9999)
    print("______________________________")
    
    while student_id in list_of_ids:
        
        print("This ID already exists. Please enter a unique ID.")
        student_id = check_int("Enter the student's ID (max - 4 digits): ", min = 0000, max = 9999)
        print("______________________________")
        
    list_of_ids.append(student_id)
    return student_id
    
def add_student(value):
    subject = subjects.keys() # this will give me the list of subjects from the subjects dictionary
    
    while True:
        
        while value != 0:
            
            id = add_student_id()
            
            students_name = {}
            
            get_student_name = check_name()
            
            print()
            
            student_scores = {}
            
            print("________subjects________")
            
            for sub in subject:
                score = check_float(f"Enter the marks for {sub}: ", min = 0, max = subjects[sub])
                
                compitence = {}
                
                compitence[grads(score, subjects[sub])] = pass_fail(score, subjects[sub])
                
                marks = {}
                
                marks[score] = compitence
                
                student_scores[sub] = marks
                
            students_name[get_student_name] = student_scores
            
            student_data.update({id: students_name})
            
            value -= 1
            
            print()
            
        print("Student data added successfully.")
        
        print()
        
        print("+++++++++++More students can be added ++++++++++++++")
        
        choice = check_choice("Do you want to add more students? (yes/no):", ["yes", "no"])
        
        if choice == "yes":
            value = check_int("how many students do you want to add? ", min = 1, max = 100)
            print()
            
        else:
            print("Exiting the student manager.")
            print("______________________________")
            break
        
def view_students_data(): #this function will view the student data
    print("_________________________________STUDENTs_DATA____________________________________")
    for id, name in student_data.items():
        print(f"ID: {id}")
        
        for student_name, sub in name.items():
            print(f"Name: {student_name}")
            
            for subject, score in sub.items():
                for marks, grade in score.items():
                    
                    for grade, result in grade.items():
                        print(f"subject:{subject} | Marks: {marks} | Grade: {grade} | Result: {result}") 
        print("____________________________________________________________________")

def view_particular_student_data(id): # this function will view the particular student data
    
    if found_id(id):
        return None
    
    elif id in student_data:
            student_name = student_data[id]
            
            for name, sub in student_name.items():
                print(f"_________{name}'s EXAMINATION RESULT_____________________")
                print(f"STUDENT ID: {id}")
                
                for sub, score in sub.items():
                    
                    for marks, grade in score.items():
                        
                        for grade, result in grade.items():
                            print(f"subject:{sub} | Marks: {marks} / {subjects[sub]} | Grade: {grade} | Result: {result}")
                            
            print(f"Total Marks: {total_marks(id)} / {sum(subjects.values())}")
            
            print(f"Percentage: {calculate_percentage(id):.2f}%")
            
            print(f"Average: {student_avg(id):.2f}")
            
            print(f"Overall Grade: {overall_grade(id)}")
            
            print(f"Overall Result: {overall_result(id)}")
            
            print("____________________________________________________________________")
            return 1
    
def calculate_percentage(id): # this function will calculate the percentage of a student
    
    if found_id(id):
        return None
    
    elif id in student_data:
        
        total_score = total_marks(id)
        
        percentage = total_score / sum(subjects.values()) * 100
        
        return percentage
    
def student_avg(id): # this function will calculate the average a student
    
    if found_id(id):
        return None
    
    elif id in student_data:
        
        total_score = total_marks(id)
        
        average = total_score / len(subjects)
        
        return average
                    
def total_marks(id): # this function will calculate the total marks of a student
    
    if found_id(id):
        return None
    
    elif id in student_data:
        students_name = student_data[id]
        
        for name, sub in students_name.items():
            total_marks = 0
            
            for subject, score in sub.items():
                
                for marks, grade in score.items():
                    total_marks += marks
                    
            return total_marks
        
def overall_grade(id): # this function will calculate the overall grade of a student using total marks and percentage the student got through every suject
    
    if found_id(id):
        return None
    
    elif id in student_data:
        
        percentage = calculate_percentage(id)
        
        if percentage >= 90:
            return "A+"
        
        elif percentage >= 80:
            return "A"
        
        elif percentage >= 70:
            return "B+"
        
        elif percentage >= 60:
            return "B"
        
        elif percentage >= 50:
            return "C+"
        
        elif percentage >= 40:
            return "C"
        
        elif percentage >= 35:
            return "D"
        else:
            return "F"

def overall_result(id): # this function will calculate the overall result of a student using total marks and percentage the student got through every suject
    
    if found_id(id):
        return None
    
    elif id in student_data:
        
        percentage = calculate_percentage(id)
        
        if percentage >= 35:
            list_of_results = []
            
            student_name = student_data[id]
            
            for name, sub in student_name.items():
                
                for subject, score in sub.items():
                    
                    for marks, grade in score.items():
                        
                        for grade, result in grade.items():
                            list_of_results.append(result)
                            
            fail_count = list_of_results.count("Fail")
            
            if fail_count >= 2:
                return "Fail"
            else:
                return "Pass"  
        else:
            return "Fail"

def percentage_grade_result(id): # this function will calculate the overall percentage, grade and result of a student
    
    if found_id(id):
        return None
    
    elif id in student_data:
        print(f"Overall percentage of {list(student_data[id].keys())[0]} is {calculate_percentage(id):.2f}%")
        
        print(f"Overall grade is {overall_grade(id)}")
        
        print(f"Overall result is {overall_result(id)}")
        
        print("______________________________")
        return 1

def subject_percentage_grade_result(id, subject):# this function will calculate the percentage, grade and result of a particular subject of a student
    
    if found_id(id):
        
        if subject not in subjects:
            print("Invalid ID and subject. Please enter a valid ID and subject.")
            
            print("______________________________")
            
            return None
        return None
    
    elif subject not in subjects:
        print("Invalid subject. Please enter a valid subject.")
        
        print("______________________________")
        
        return None
    
    elif id in student_data and subject in subjects:
        
        students_name = student_data[id]
        
        for name, sub_dict in students_name.items():
            
            for sub, score in sub_dict.items():
                if sub == subject:
                    
                    for marks, grade in score.items():
                        
                        for grade,result in grade.items():
                            print("______________________________")
                            
                            print(f"{name}'s Percentge in {subject} is {marks / subjects[subject] * 100:.2f}%")
                            
                            print(f"Grade in {subject} is {grade}")
                            
                            print(f"Result in {subject} is {result}")
                            
                            print("______________________________")
                            
                            return 1

def display_class_average(): # this function will display the class average
    
    class_total = 0
    total_students = len(student_data)
    
    for id, name in student_data.items():
        
        for student_name, sub in name.items():
            
            for subject, score in sub.items():
                
                for marks, grade in score.items():
                    
                    class_total += marks
                    
    print(f"The class average is {class_total / total_students:.2f}")
    
    print("______________________________")
    
    return 1

def class_average_subject(subject): # this function will display the class average in a particular subject
    
    if subject not in subjects:
        print("Invalid subject. Please enter a valid subject.")
        print("______________________________")
        return None
    
    class_total_subject = 0
    
    total_students = len(student_data)
    
    for id, name in student_data.items():
        
        for student_name, sub_dict in name.items():
            
            for sub, score in sub_dict.items():
                if sub == subject:
                    
                    for marks, grade in score.items(): 
                        class_total_subject += marks
                        
    print(f"The class average in {subject} is {class_total_subject / total_students:.2f}")
    
    print("______________________________")
    
    return 1

def display_class_rankings(): #  this function will display the class rankings
    
    total_marks_list = []
    
    for id, name in student_data.items():
        
        for student_name, sub in name.items():
            total_marks = 0
            
            for subject, score in sub.items():
                
                for marks, grade in score.items():
                    total_marks += marks
                    
            total_marks_list.append((id, student_name, total_marks))
            
    top_students = sorted(total_marks_list, key=lambda x: x[2], reverse=True)
    
    i = 1
    
    print("_______________Stuent Rankings Based on Total Marks_______________")
    
    for id, name, total in top_students:
        
        print(f"{i}.ID: {id} | Name: {name} | Total Marks: {total}")
        
        i += 1
        
    print("______________________________")
    
    return 1

def class_rankings_in_subject(subject): # this funcion will display the class rankings in a particular subject
    
    if subject not in subjects:
        print("Invalid subject. Please enter a valid subject.")
        print("______________________________")
        return None
    
    elif subject in subjects:
        
        subject_marks_list = []
        
        for id, name in student_data.items():
            
            for student_name, sub_dict in name.items():
                
                for sub, score in sub_dict.items():
                    
                    if sub == subject:
                        for marks, grade in score.items():
                            subject_marks_list.append((id, student_name, marks))
                            
        print(f"_______________Stuent Rankings Based on Marks in {subject}_______________")
        
        top_students = sorted(subject_marks_list, key=lambda x: x[2], reverse=True)
        i = 1
        
        for id, name, marks in top_students:
            print(f"{i}.ID: {id} | Name: {name} | Marks in {subject}: {marks}")
            i += 1
            
        print("______________________________")
        return 1
    
        

def display_count_pass_fail_students(value): # this function will count the number of students who passed and failed and display them
    
    pass_fail_dic = {}
    
    total_pass_fail_results = {"Pass": 0, "Fail": 0}
    
    for id, name in student_data.items():
        
        student_with_pass_fail = {}
        
        for student_name, sub in name.items():
            student_with_pass_fail[student_name] = overall_result(id)
            total_pass_fail_results[overall_result(id)] += 1
            
        pass_fail_dic[id] = student_with_pass_fail
        
    if value == 1:
        
        print(f"Number of students who passed the exams: {total_pass_fail_results['Pass']}")
        
        print("______________STUDENTS WHO PASSED THE EXAMS________________")
        
        for id, student in pass_fail_dic.items():
            
            for name, result in student.items():
                
                if result == "Pass":
                    print(f"ID: {id} | NAME: {name} | RESULT: {result}")
                    
        print("______________________________")
        
        return 1
    
    elif value == 2:
        
        print(f"Number of students who faild the exams: {total_pass_fail_results['Fail']}")
        
        print("______________STUDENTS WHO FAILED THE EXAMS________________")
        
        for id, student in pass_fail_dic.items():
            
            for name, result in student.items():
                if result == "Fail":
                    
                    print(f"ID: {id} | NAME: {name} | RESULT: {result}")
                    
        print("______________________________")
        
        return 1
        
def option1(): # menu option function 1 for menu choice
    
    value = check_int("How many students do you want to add? ", min = 1, max = 100)
    
    print("______________________________")
    
    add_student(value)

def option2():
    
    while True:
        
        if check_empty_dic():
            break
        
        view_students_data()
        break

def option3(): # this function will review the data of a particular student if the student exists this function will break else it will continue untill the user enter a valid student
    
    while True:
        
        if check_empty_dic():
            break
        
        k = view_particular_student_data(check_int("Enter the id of the student whose data you want to view: "))
        print()
        
        if k == None:
            continue
        else:
            break

def option4():# this opeition function funtion will work lika a another menu and also check the user input valid students id or subjecs for performing operations and will repeat untill user inter valid inputs
    while True:
        
        if check_empty_dic():
            break
        
        print("________________What do you want to check?________________")
        
        print("1. Overall percentage, grade and result of a student")
        
        print("2. Percentage, grade and result of a particular subject of a student")
        
        print("3. go back to main menu")
        
        print("_______________________________________________")
        
        desition = check_int("Enter your choice: ", min = 1, max = 3)
        
        print("______________________________")
        
        if desition == 1:
            
            while True:
                
                k = percentage_grade_result(check_int("Enter the ID of the student whose information you want to check: "))
                
                print()
                
                if k == None:
                    continue
                else:
                    break
                
        elif desition == 2:
            
            while True:
                
                id = check_int("Enter the ID of the student: ")
                
                subject = check_string(f"Enter the subject name (can only chose from thses subjects[ {', '.join(subjects.keys())} ]) : ").capitalize()
                
                print("______________________________")
                
                k = subject_percentage_grade_result(id, subject)
                
                print()
                
                if k == None:
                    continue
                else:
                    break
                
        elif desition == 3:
            break
        
        else:
            print("Invalid choice. Please enter a number between 1 and 3.")
            print("______________________________")
            continue

def option5():# this opeition function funtion will work lika a another menu and also check the user input valid students id or subjecs for performing operations and will repeat untill user inter valid inputs
    
    while True:
        
        if check_empty_dic():
            break
        
        print("________________What do you want to check?________________")
        
        print("1. Calss average")
        
        print("2. class average in a particular subject")
        
        print("3. go back to main menu")
        
        print("_______________________________________________")
        
        desition = check_int("Enter your choice: ", min = 1, max = 3)
        
        print("______________________________")
        
        if desition == 1:
            
            while True:
                
                k = display_class_average()
                
                if k == None:
                    continue
                else:
                    break
                
        elif desition == 2:
            
            while True:
                
                subject = check_string(f"Enter the subject name (can only chose from these subjects[ {', '.join(subjects.keys())} ]) : ").capitalize()
                
                print("______________________________")
                
                k = class_average_subject(subject)
                
                if k == None:
                    continue
                else:
                    break
                
        elif desition == 3:
            break

def option6():# this opeition function funtion will work lika a another menu and also check the user input valid students id or subjecs for performing operations and will repeat untill user inter valid inputs
    
    while True:
        
        if check_empty_dic():
            break
        
        print("_________________What do you want to check?_________________")
        
        print("1. class rankings based on total marks")
        
        print("2. class rankings based on marks in a particular subject")
        
        print("3. go back to main menu")
        
        print("________________________________________________")
        
        desition = check_int("Enter your choice: ", min = 1, max = 3)
        
        print("______________________________")
        
        if desition == 1:
            
            while True:
                
                k = display_class_rankings()
                
                if k == None:
                    continue
                else:
                    break
                
        elif desition == 2:
            
            while True:
                
                subject = check_string(f"Enter the subjec name (can only chose from these subjects[ {', '.join(subjects.keys())} ]) : ").capitalize()
                
                print("______________________________")
                
                k = class_rankings_in_subject(subject)
                
                if k == None:
                    continue
                else:
                    break
        elif desition == 3:
            break

def option7():# this opeition function funtion will work lika a another menu and also check the user input valid students id or subjecs for performing operations and will repeat untill user inter valid inputs
    
    while True:
        
        if check_empty_dic():
            break
        
        print("________________What do you want to check?________________")
        
        print("1. students who passed the exams")
        
        print("2. students who failed the exams")
        
        print("3. go back to main menu")
        
        print("________________________________________________")
        desition = check_int("Enter your choice: ", min = 1, max = 3)
        
        print("______________________________")
        
        if desition == 1:
            
            while True:
                
                k = display_count_pass_fail_students(desition)
                
                if k == None:
                    continue
                else:
                    break
                
        elif desition == 2:
            
            while True:
                
                k = display_count_pass_fail_students(desition)
                
                if k == None:
                    continue
                else:
                    break
                
        elif desition == 3:
            break

def update_student_name(id):# this function will update the student name in the dictionary
    
    if found_id(id):
        return None
    
    elif id in student_data:
        
        new_name = student_data[id]
        
        for name, sub in new_name.items():
            
            print(f"Current name of the student is {name}")
            
            updated_name = check_name()
            
            student_data[id] = {updated_name : sub}
            
            print("Student name updated successfully.")
            
            print("______________________________")
            
        return 1

def update_student_marks(id): # this function will update the marks in every subject the dictionary
    
    if found_id(id):
        
        return None
    
    elif id in student_data:
        
        name = student_data[id]
        
        for student_name, sub in name.items():
            
            updated_subject_dict = {}
            
            for subject, score in sub.items():
                
                for marks, grade in score.items():
                    
                    print(f"Current marks of {student_name} in {subject} is {marks}")
                    
                    updated_mark = check_float(f"Enter the new marks for {subject}: ", min= 0, max = subjects[subject])
                    
                    grade_key = grads(updated_mark, subjects[subject])
                    
                    result_value = pass_fail(updated_mark, subjects[subject])
                    
                    updated_subject_dict[subject] = {updated_mark: {grade_key: result_value}}
                    
                    print("______________________________")
                    
            student_data[id] = {student_name : updated_subject_dict}
            
        print(f"Marks are updated successfully for {student_name}.")
        
        return 1
    
def update_student_subject_marks(id, subject):# this function will update the marks in a particular subject
    if found_id(id):
        
        if subject not in subjects:
            print("Invalid ID and subject. Please enter a valid ID and subject.")
            
            print("______________________________")

        return None
    
    elif subject not in subjects:
        print("Invalid subject. Please enter a valid subject.")
        
        print("______________________________")
        
        return None

    elif subject in subjects and id in student_data:

        name = student_data[id]

        for student_name, sub_dict in name.items():
            updated_subject_dict = {}

            for sub, score in sub_dict.items():
                
                if sub == subject:

                    for marks, grade in score.items():

                        print(f"Current marks of {student_name} in {subject} is {marks}")

                        updated_mark = check_float(f"Enter the new marks for {subject}: ", min= 0, max = subjects[subject])

                        updated_subject_dict[subject] = {updated_mark: {grads(updated_mark, subjects[subject]): pass_fail(updated_mark, subjects[subject])}}

                        print("______________________________")
                
                else:
                    updated_subject_dict[sub] = score
            
            student_data[id] = {student_name : updated_subject_dict}

        print(f"Marks are updated successfully for {student_name}.")

        return 1

def option8():# this opeition function funtion will work lika a another menu and also check the user input valid students id or subjecs for performing operations and will repeat untill user inter valid inputs
    
    while True:
        
        if check_empty_dic():
            break
        
        print("_________________Update Student Data_________________")
        
        print("1. Update a student's name")
        
        print("2. update a student's marks in all subjects")
        
        print("3. update a student's marks in a particular subject")
        
        print("4. go back to main menu")
        
        print("________________________________________________")
        
        desition = check_int("Enter your choice: ", min = 1, max = 4)
        
        print("______________________________")
        
        if desition == 1:
            
            while True:
                
                k = update_student_name(check_int("Enter the Id of the student whose name you want to update: "))
                
                if k == None:
                    continue
                else:
                    break
                
        elif desition == 2:
            
            while True:
                
                k = update_student_marks(check_int("Enter the Id of the student whose marks you want to update: "))
                
                if k == None:
                    continue
                else:
                    break
                
        elif desition == 3:
            
            while True:
                
                id = check_int("Enter the ID of the student whose marks you want to update in a particular subject: ")
                
                subject = check_string(f"Enter the subject name you can update only these [{', '.join(subjects.keys())}] : ").capitalize()
                
                print("______________________________")
                
                k = update_student_subject_marks(id, subject)
                
                if k == None:
                    continue
                else:
                    break
                
        elif desition == 4:
            break

def menu_choice(): # this function will display the menu and take the user input to go through every opeiont function
    
    print("____________________________________________________")
    
    choice = check_int("please select an option: ", min = 1, max = 9)
    
    while choice in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
        
        if choice == 1:
            option1()
            
        elif choice == 2:
            option2()
            
        elif choice == 3:
            option3()
            
        elif choice == 4:
            option4()
            
        elif choice == 5:
            option5()    
               
        elif choice == 6:
            option6() 
            
        elif choice == 7:
            option7()
            
        elif choice == 8:
            option8()
            
        elif choice == 9:
            print("Exiting the student manager.")
            print("______________________________")
            exit()
            
        menu()
        
        choice = check_int("please select an option: ", min = 1, max = 9)
        
        print()

def menu(): # this is for only print the menu
    
    print()
    print("_________Welcome to the Student Manager!___________")
    print()
    print("1. Add Student")
    
    print("2. Display students data")
    
    print("3. View a particular student's data")
    
    print("4. Check percentage, grades, averages and results of a student also get presentage, grade and result of a perticular subject")
    
    print("5. Display class average and average in a particular subject")
    
    print("6. Display class rankings based on total marks and also in a particular subject")
    
    print("7. Display students who passed and failed")
    
    print("8. update any student's data")
    
    print("9. Exit")
    
def main(): # main function this function will ask us to add some extra subjects before we start
    
    print(f"Before we Start, you have these {", ".join(list(subjects.keys()))} subjects by default in your curriculum each with 100 marks.")
    
    print("do you want to add some extra subjects acording to you class's curriculum? (yes/no): ", end="")
    
    choice = check_choice("", ["yes", "no"])
    
    if choice == "yes":
        add_subjects()
        
    else:
        print("No extra subjects will be added")
        print("______________________________")
        
    menu()
    
    menu_choice()
    
if __name__ == "__main__":
    main()
            