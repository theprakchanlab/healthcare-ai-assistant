# voter_eligibility.py

age = int(input("Enter your age: "))

if age >= 18:
    print("Congratulations! You are eligible to vote.")
else:
    print(f"Sorry, you are not eligible. You need {18 - age} more years to vote.")