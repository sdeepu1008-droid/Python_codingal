english = int(input("Enter your English marks: "))
science = int(input("Enter your Science marks: "))
hindi = int(input("Enter your Hindi marks: "))
math = int(input("Enter your Math marks: "))
sum = english + science + hindi + math
perc = (sum/400)*100
print("Your total marks are:", sum)
print("Your average marks are:", perc)
