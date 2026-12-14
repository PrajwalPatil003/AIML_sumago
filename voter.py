#4. voter Eligibility
age = int(input("Enter age of Candidate: "))
if age>=18:
    print("Candidate Eligible for voting")
elif age <= 0:
    print("Invalid Candidate")
else:
    print("Candidate not Eligible for voting")