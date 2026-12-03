def get_valid_number(text, allow_zero = True):
    while True:
        try:
            num = float(input(text))

            if num < 0 or (num == 0 and not allow_zero):
                print("Please enter a valid positive number!")
                continue

            return num

        except ValueError:
            print("This should be a number!")

def get_exam_count():
    while True:
        try:
            exam_num = int(input("How many exams : "))

            if exam_num <= 0:
                print("Please enter a positive whole number.")
                continue

            return exam_num

        except ValueError:
            print("Please enter a valid whole number!")
    
def get_exam_scores(exam_num, total_score):
    exam_scores = []
    max_exam_score = total_score / exam_num
    display_max_score = round(max_exam_score, 2)

    for i in range(exam_num):
        while True:
            val = get_valid_number(
                f"Enter exam score number {i + 1} : "
            )

            if val > max_exam_score:
                print(f"Maximum allowed score is {display_max_score:.2f}")
                continue

            exam_scores.append(val)
            break

    return exam_scores

def get_passing_percentage():
    while True:
        percentage = get_valid_number("Enter passing percentage: ")

        if percentage < 1 or percentage > 100:
            print("The percentage should be from 1 to 100")
            continue

        return percentage / 100

def calculate():
    name = input("What is your name : ").strip()
    total_score = get_valid_number("Enter the total score : ", allow_zero = False)
    passing_percentage = get_passing_percentage() 
    passing_grade = total_score * passing_percentage
    exams_num = get_exam_count()
    exam_scores = get_exam_scores(exams_num, total_score)
    total_obtained = sum(exam_scores)

    average = round(total_obtained/exams_num, 2)

    if total_obtained >= passing_grade:
        result = "PASSED"
        final_message = "Congratulations! You passed."
    else:
        result = "FAILED"
        final_message = "Unfortunately, you did not pass."

    print(f"""
    ================================
         STUDENT GRADE REPORT
    ================================

    Student Name: {name}
    Total Score: {total_score:.2f}
    Passing Grade: {passing_grade:.2f}
    Total Obtained: {total_obtained:.2f}
    Average Score: {average:.2f}

    Result: {result}
    {final_message}

    ================================
    """)
   
def main():
    print("Welcome to student grade calculator!")
    calculate()

if __name__ == "__main__":
    main()