# Name: Peter Agaiby
# Date: June 24, 2026
# Assignment: A3 — Flash Cards
#AI assistance used: I had an issue where the score kept carrying over when the user played again.
#Another bug occurred when a division problem generated a divisor of zero, causing the program to crash.


# This program creates math flashcards for elementary-school students.

# — Set Up Variables
import random

correct = 0
attempted = 0
play_again = "Y"

#  — Welcome the Player
print("Welcome to the 3311 Flashcard system!")
name = input("Please enter your name, one word only: ")
print("Hi, " + name + ". Welcome to the 3311 Flashcard system!")

#  — Start the Play-Again Loop
while play_again == "Y":

    # — Ask Which Operation
    print("\nChoose the problem type.")
    print('Enter "A" for addition, "S" for subtraction, "M" for multiplication, and "D" for division.')
    problem_type = input("Your choice: ").upper()

    while problem_type != "A" and problem_type != "S" and problem_type != "M" and problem_type != "D":
        print("Invalid choice. Please enter A, S, M, or D.")
        problem_type = input("Your choice: ").upper()

    # — Ask for the Range and Count
    print("\nSet the range for the values in your problems.")
    low = int(input("Enter the lowest value for the problem numbers: "))
    high = int(input("Enter the highest value for the problem numbers: "))

    while low > high:
        print("The lowest value cannot be greater than the highest value.")
        low = int(input("Enter the lowest value for the problem numbers: "))
        high = int(input("Enter the highest value for the problem numbers: "))

    num_problems = int(input("Enter the number of problems you wish to work: "))

    correct = 0
    attempted = 0

    # — Loop Once Per Problem
    for i in range(num_problems):

        # — Make Two Random Numbers
        f1 = random.randint(low, high)
        f2 = random.randint(low, high)

        # — Build the Problem
        if problem_type == "A":
            answer = f1 + f2
            problem = str(f1) + " + " + str(f2) + " = "

        elif problem_type == "S":
            minuend = f1 + f2
            subtrahend = f1
            answer = f2
            problem = str(minuend) + " - " + str(subtrahend) + " = "

        elif problem_type == "M":
            answer = f1 * f2
            problem = str(f1) + " x " + str(f2) + " = "

        elif problem_type == "D":
            while f2 == 0:
                f2 = random.randint(low, high)

            dividend = f1 * f2
            divisor = f2
            answer = f1
            problem = str(dividend) + " / " + str(divisor) + " = "

        # — Show It, Read It, Check It
        response = int(input(problem))
        attempted = attempted + 1

        if response == answer:
            print("Correct. Great job!")
            correct = correct + 1
        else:
            print("Incorrect. Correct answer is " + str(answer) + ".")

    # — Show the Session Results
    percent = correct / attempted * 100

    print("\nProblems correct: " + str(correct))
    print("Problems attempted: " + str(attempted))
    print("Percentage correct: " + str(round(percent, 1)) + "%")

    # — Ask to Play Again
    play_again = input("\nWould you like to play again? Enter Y or N: ").upper()

# — Say Goodbye
print("Thank you, " + name + ", for using the 3311 Flashcard system!")
