# 7. Job interview eligibility
age = int(input("Age: "))
percentage = int(input("Percentage: "))
backlogs = int(input("Backlogs: "))

if age < 21 or age > 30:
    print("Not eligible: Age must be between 21 and 30")
elif percentage < 60:
    print("Not eligible: Percentage must be at least 60")
elif backlogs != 0:
    print("Not eligible: Backlogs must be zero")
else:
    print("Eligible for Interview")