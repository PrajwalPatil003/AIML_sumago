# 9. Bonus calculation
salary = int(input("Salary: "))
service = int(input("Service: "))

if service >= 10:
    bonus = salary * 10 // 100
elif service >= 5:
    bonus = salary * 5 // 100
else:
    bonus = 0

total_salary = salary + bonus
print("Bonus:", bonus)
print("Total salary:", total_salary)