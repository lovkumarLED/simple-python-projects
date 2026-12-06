student_data = {} # this dictionary will hold student names as keys and their grades as values
total_score_for_all_students = {"Math": 100, "science": 100, "English": 100, "History": 100, "computer": 100, "Art": 100}


def add_student(): # this function will add students and their grads to the student_data
    subject = ["Math", "Science", "English", "History", "Computer", "Art"] 
    
    while True:
        try:
            name = str(input("Enter the student's name: ")).strip().capitalize()
        except ValueError:
            print("Invalid input. Please enter a valid name.")
            continue
        name = name.strip()
        if name == "" or name.isdigit():
            print("Invalid input. Please enter a valid name.")
            continue

        student_scores = {}
        for sub in subject:
            while True:
                try:
                    score = float(input(f"Enter the score of {sub}: "))
                except ValueError:
                    print("Invalid input. Please enter numbers only.")
                    continue
                if score >= 0 and score <= 100: # this will check if the score is between 0 and 100, if not it will ask the user to enter a valid score
                    print(f"Score for {sub} added successfully.")
                    student_scores[sub] = score # add the subject and score to the student's data
                    break
                else:
                    print("Invalid score. Please enter a number between 0 and 100.")
                    continue
            
            
        student_data.update({name: student_scores})# add the student's name and their scores to the main dictionary
        print(f"do you want to add another student? (yes/no)")
        choise =""
        while True:
            try:
                choise = input().lower().strip()
            except ValueError:
                print("Invalid input. please enter yes or no")
                continue
            if choise in ['yes', 'no']:
                break
            elif choise.isdigit():
                print("Invalid input. Please enter 'yes' or 'no', not numbers.")
                continue
            else:
                print("Invalid input. Please enter 'yes' or 'no'.")
                continue
        if choise == "yes":
            continue
        elif choise == "no":
            break


def calculate_average(name): # this function will calculate the average score for each student
    if name in student_data:
        scores_dic = student_data[name] # it will give me the scores (value) related to the name (key)
        only_score_list = list(scores_dic.values()) # this will give me only the scores in a list
        total = sum(only_score_list) 
        percentage = total / sum(total_score_for_all_students.values()) * 100 # this will calculate the average score as a percentage
        return percentage
    else:
        print("Student not found.")
        return None
    

def grade_calculator(percentage): # this function will calculate the grade based on the percentage
    if percentage>=90:
        grade='A+'
    elif percentage>=80:
        grade='A'
    elif percentage>=70:
        grade='B+'
    elif percentage>=60:
        grade='B'
    elif percentage>=50:
        grade='C+'
    elif percentage>=40:
        grade='C'
    elif percentage>=30:
        grade='D'
    else:
        grade='F'
    return grade


def print_all_data():
    if student_data == {}:
        print("No student data available.")
        return
    for name in student_data:
        percentage = calculate_average(name)
        grade = grade_calculator(percentage)
        print(f"{name} has an average score of {percentage:.2f}% and a grade of {grade}.")

 
def main():
    i = ""
    print("Welcome to the Student Grade Calculator!")
    print("Please select an option: \n1. Add student data\n2. View all student data\n3. Calculate all student averages and grades\n4. View a specific student's average and grade\n5. calculate grade of a specific student\n6. Exit\n")
    while i!= 6:
        print("Enter the number corresponding to your choice: ", end="")
        try:
            i = int(input())
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 6, don't enter characters.")
            continue
        if i == 1:
            add_student()
        elif i == 2:
            for name, scores in student_data.items():
                print(f"{name} has the following scores in each subject: {scores}")
        elif i == 3:
            print_all_data()
        elif i == 4:
            while True:
                try:
                    name = input("Enter the student's name to view their average and grade: ").capitalize().strip()
                except ValueError:
                    print("Invalid input. Please enter a valid name.")
                    continue
                if name in student_data:
                    print(f"{name} has the following scores in each subject: {student_data[name]}")
                    break
                elif name.isdigit():
                    print("Invalid input. don't enter numbers.")
                    continue
                else:
                    print("Student not found.")
                    continue
        elif i == 5:
            while True:
                try:
                    name = input("Enter the student's name to calculate their average and grade: ").capitalize().strip()
                except ValueError:
                    print("Invalid input. Please enter a valid name.")
                    continue
                if name in student_data:
                    percentage = calculate_average(name)
                    grade = grade_calculator(percentage)
                    print(f"{name} has an average score of {percentage:.2f}% and a grade of {grade}.")
                    break
                elif name.isdigit():
                    print("Invalid input. don't enter numbers.")
                    continue
                else:
                    print("Student not found.")
                    continue
        elif i == 6:
            print("Exiting the program. Goodbye!")
            exit()
        else:
            print("Invalid option. Please enter a number between 1 and 6.")
            continue

if __name__ == "__main__":
    main()