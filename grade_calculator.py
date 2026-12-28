science = int(input("enter your science marks :- "))
maths = int(input("enter your maths marks :- "))
english = int(input("enter your english marks :- "))
hindi = int(input("enter your hindi marks :- "))
marathi = int(input("enter your marathi marks :- "))

marks = [science , maths , english,  hindi, marathi]

total = sum(marks )

print(total)

percentage = total / (len(marks)*100)*100


if percentage >= 90:
    grade = "A"
elif percentage >= 80:
    grade = "B"
elif percentage >= 70:
    grade = "C"
elif percentage >= 60:
    grade = "D"
elif percentage >= 50:
    grade = "E"
elif percentage >= 40:
    grade = "F"
else:
    grade = "fail"

print(f"Total: {total}, Percentage: {percentage}, Grade: {grade}")
