# Grade Checker
law_score = None
calculus_score = None
cs_score = None
while law_score is None or calculus_score is None or cs_score is None: #my magnum opus. Le loop de loop. Will run until all three courses have their scores entered.
    course_name = input("Enter the course name, either Law, Calculus, or CS: ") #this line prompts the user to input the course name and stores it in the variable course_name
    if course_name == "Law" or course_name == "law": #gotta account for all options. Also, the start of a very long if statement and the obligatory operator. Sorry not sorry
        quiz_scores = [float(x) for x in input("Enter the scores separated by spaces: ").split()] #took me forever to figure out how to do this, but this line prompts the user to input the quiz scores separated by spaces, splits the input into a list of strings, converts each string to a float, and stores the resulting list in the variable quiz_scores. deserves a grade by itself lowk
        for score in quiz_scores:
            if score < 0 or score > 100:
                print("Invalid score entered. Please enter scores between 0 and 100.") #gotta account for those trying to square a circle.
                exit()
        total = 0
        count = 0
        for score in quiz_scores:
            total += score
            count += 1
        if count > 0:
            quiz_average = total / count #might have been easier to use the import statistics module but by the time I had realised I was too far gone. Essentially, it is a loop that iterates through the list of quiz scores, adds each score to a running total, and increases a counter for each score. After the loop, it calculates the average by dividing the total by the count of scores. This average is then stored in the variable quiz_average.
        else:
            print("No scores entered.")
            continue
        midterm_score = float(input("Enter the midterm score: "))
        if midterm_score < 0 or midterm_score > 100:
            print("Invalid score entered. Please enter a single score between 0 and 100.")
            exit()
        final_score = float(input("Enter the final exam score: "))
        if final_score < 0 or final_score > 100:
            print("Invalid score entered. Please enter a single score between 0 and 100.")
            exit()
        law_score = (quiz_average * 0.2) + (midterm_score * 0.3) + (final_score * 0.5) #this is why I needed the large if statement, because different courses have different weightings. Also I wanted to show off
        score = law_score
    elif course_name == "Calculus" or course_name == "calculus":
        quiz_scores = [float(x) for x in input("Enter the scores separated by spaces: ").split()]
        for score in quiz_scores:
            if score < 0 or score > 100:
                print("Invalid score entered. Please enter scores between 0 and 100.")
                exit()
        total = 0
        count = 0
        for score in quiz_scores:
            total += score
            count += 1
        if count > 0:
            quiz_average = total / count
        else:
            print("No scores entered.")
            continue
        midterm_score = float(input("Enter the midterm score: "))
        if midterm_score < 0 or midterm_score > 100:
            print("Invalid score entered. Please enter a single score between 0 and 100.")
            exit()
        final_score = float(input("Enter the final exam score: "))
        if final_score < 0 or final_score > 100:
            print("Invalid score entered. Please enter a single score between 0 and 100.")
            exit()
        calculus_score = (quiz_average * 0.25) + (midterm_score * 0.35) + (final_score * 0.4)
        score = calculus_score
    elif course_name == "CS" or course_name == "cs" or course_name == "Computer Science" or course_name == "computer science":
        quiz_scores = [float(x) for x in input("Enter the scores separated by spaces: ").split()]
        for score in quiz_scores:
            if score < 0 or score > 100:
                print("Invalid score entered. Please enter scores between 0 and 100.")
                exit()
        total = 0
        count = 0
        for score in quiz_scores:
            total += score
            count += 1
        if count > 0:
            quiz_average = total / count
        else:
            print("No scores entered.")
            continue
        midterm_score = float(input("Enter the midterm score: "))
        if midterm_score < 0 or midterm_score > 100:
            print("Invalid score entered. Please enter a single score between 0 and 100.")
            exit()
        final_score = float(input("Enter the final exam score: "))
        if final_score < 0 or final_score > 100:
            print("Invalid score entered. Please enter a single score between 0 and 100.")
            exit()
        cs_score = (quiz_average * 0.3) + (midterm_score * 0.3) + (final_score * 0.4)
        score = cs_score
    else:
        print("Invalid course name entered. Please enter either Law, Calculus, or CS.") #end of very big if statement. Genuinely would like to know a more efficient way of doing this
        continue
    print(f"Your final score for {course_name} is: {score:.2f}") #rounding to 2dp
    if score >= 85: #I could have assigned more variables but I was like nah. A print statement does the job and i realised I didn't need to record the letter grade, merely the score
        print("Congratulations! Your grade is an A+.")
    elif score >= 80:
        print("Congratulations! Your grade is an A.")
    elif score >= 75:
        print("Congratulations! Your grade is a B+.")
    elif score >= 70:
        print("Congratulations! Your grade is a B.")
    elif score >= 65:
        print("Congratulations! Your grade is a C+.")
    elif score >= 60:
        print("Congratulations! Your grade is a C.")
    else:
        print("Unfortunately, your grade is below a C.")
    if score >= 60:
        print("You have passed the course.")
    else:
        print("You have failed the course.") #so yeah this if block runs through the scores of all three courses and prints out the letter grade and whether the user has passed or failed the course based on the score.
weighted_average_score = (law_score*3 +calculus_score*4 +cs_score*4)/11
print(f"Your weighted average score is: {weighted_average_score:.2f}") #decided to experiment with an f-string. the average is calculated in the line before by multiplying each course by its credit hours and then dividing to find the mean
if weighted_average_score >= 80:
    print("Congratulations! Your overall GPA is a 4.0.")
elif weighted_average_score >= 75:
    print("Congratulations! Your overall GPA is a 3.5.")
elif weighted_average_score >= 70:
    print("Congratulations! Your overall GPA is a 3.0.")
elif weighted_average_score >= 65:
    print("Congratulations! Your overall GPA is a 2.5.")
elif weighted_average_score >= 60:
    print("Congratulations! Your overall GPA is a 2.0.")
else:
    print("Unfortunately, your overall GPA is below a 2.0.") #and we're done. This is just another if block for printing out the GPA.
#119 lines of code for a grade checker. I don't want to think about what I'd have done if you asked for like 5 courses
