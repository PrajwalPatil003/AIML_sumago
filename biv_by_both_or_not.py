# 8. Divisible by 2 and/or 3
number = int(input("Number: "))

if number % 2 == 0 and number % 3 == 0:
    print("Divisible by both 2 and 3")
elif number % 2 == 0:
    print("Divisible by 2 only")
elif number % 3 == 0:
    print("Divisible by 3 only")
else:
    print("Divisible by neither")