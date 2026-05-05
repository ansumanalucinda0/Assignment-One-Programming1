# Question 2: Average Score Calculator with Error Handling
try:
        score1 = float(input("Enter the first test score: "))
        score2 = float(input("Enter the second test score: "))
        score3 = float(input("Enter the third test score: "))
        if score1 <= 0 or score1 >= 100 or score2 <= 0 or score2 >= 100 or score3 <= 0 or score3 >= 100:
            raise ValueError("Scores must be between 0 and 100")
        average = (score1 + score2 + score3) / 3

        print("Scores: " + str(score1) + ", " + str(score2) + ", " + str(score3))
        print("The average score is: " +str(average))

except ValueError:
        # Error handling for non-numeric inputs
        print("Error: Please enter valid numeric values for the test scores.")

