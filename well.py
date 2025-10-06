print("=== STUDENT GRADE CALCULATOR ===")
print()

# Get student information
student_name = input("Enter student name: ")

# Main menu loop
while True:
    print("\n=== GRADE CALCULATOR MENU ===")
    print("1. Calculate Course Grade")
    print("2. Grade Multiple Assignments")
    print("3. Check Pass/Fail Status")
    print("4. Calculate GPA Point")
    print("5. Grade Comparison Tool")
    print("6. Exit")
    print()

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        # Feature 1: Calculate Course Grade
        print("\n--- Calculate Course Grade ---")
        num_assignments = int(input("How many assignments? "))

        total = 0
        for i in range(num_assignments):
            score = float(input(f"Enter score for assignment {i+1}: "))
            total += score

        average = total / num_assignments

        # Determine letter grade
        if 90 <= average <= 100:
            grade = "A"
        elif 80 <= average < 90:
            grade = "B"
        elif 70 <= average < 80:
            grade = "C"
        elif 60 <= average < 70:
            grade = "D"
        else:
            grade = "F"

        print(f"\nStudent: {student_name}")
        print(f"Average Score: {average:.2f}")
        print(f"Letter Grade: {grade}")

        if grade == "A":
            print("Excellent work!")
        elif grade == "B":
            print("Great job!")
        elif grade == "C":
            print("Good effort, keep improving!")
        elif grade == "D":
            print("You passed, but aim higher next time.")
        else:
            print("Don't give up! You can do better!")

    elif choice == "2":
        # Feature 2: Grade Multiple Assignments
        print("\n--- Grade Multiple Assignments ---")
        total = 0
        count = 0

        while True:
            score = float(input("Enter assignment score: "))
            total += score
            count += 1
            more = input("Add another assignment? (yes/no): ").lower()
            if more != "yes":
                break

        if count > 0:
            average = total / count
            print(f"\nTotal Assignments: {count}")
            print(f"Average Score: {average:.2f}")
        else:
            print("No assignments entered!")

    elif choice == "3":
        # Feature 3: Check Pass/Fail Status
        print("\n--- Pass/Fail Checker ---")
        passing_score = float(input("Enter required passing score: "))
        student_score = float(input("Enter your score: "))

        if student_score >= passing_score:
            print("\nStatus: PASS ✅")
            print("Congratulations! Keep it up!")
        else:
            needed = passing_score - student_score
            print("\nStatus: FAIL ❌")
            print(f"You need {needed:.2f} more points to pass.")
            print("Don't give up! You can do better next time!")

    elif choice == "4":
        # Feature 4: Calculate GPA Point
        print("\n--- GPA Calculator ---")
        letter = input("Enter letter grade (A, B, C, D, F): ").upper()

        if letter == "A":
            gpa = 4.0
        elif letter == "B":
            gpa = 3.0
        elif letter == "C":
            gpa = 2.0
        elif letter == "D":
            gpa = 1.0
        elif letter == "F":
            gpa = 0.0
        else:
            print("Invalid letter grade entered!")
            continue

        print(f"GPA Point Value: {gpa}")

    elif choice == "5":
        # Feature 5: Grade Comparison Tool
        print("\n--- Grade Comparison ---")
        name1 = input("Enter first student's name: ")
        score1 = float(input(f"Enter {name1}'s score: "))
        name2 = input("Enter second student's name: ")
        score2 = float(input(f"Enter {name2}'s score: "))

        if score1 > score2:
            diff = score1 - score2
            print(f"\n{name1} scored higher than {name2} by {diff:.2f} points.")
        elif score2 > score1:
            diff = score2 - score1
            print(f"\n{name2} scored higher than {name1} by {diff:.2f} points.")
        else:
            print("\nBoth students scored equally. Great teamwork!")

    elif choice == "6":
        # Exit
        print(f"\nGoodbye {student_name}! Keep up the good work!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 6.")