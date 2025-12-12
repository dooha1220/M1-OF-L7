# Program to calculate average marks and grade

# Input marks of 5 subjects
m1 = float(input("Enter marks of Subject 1: "))
m2 = float(input("Enter marks of Subject 2: "))
m3 = float(input("Enter marks of Subject 3: "))
m4 = float(input("Enter marks of Subject 4: "))
m5 = float(input("Enter marks of Subject 5: "))

# Calculate average
avg = (m1 + m2 + m3 + m4 + m5) / 5

print("\nAverage Marks =", avg)

# Grade calculation
if 91 <= avg <= 100:
    grade = "A2"
elif 81 <= avg <= 90:
    grade = "A3"
elif 71 <= avg <= 80:
    grade = "B1"
elif 61 <= avg <= 70:
    grade = "B2"
elif 51 <= avg <= 60:
    grade = "C1"
elif 41 <= avg <= 50:
    grade = "C2"
elif 33 <= avg <= 40:
    grade = "D"
else:
    grade = "E2"

print("Grade =", grade)
