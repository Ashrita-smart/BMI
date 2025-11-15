#Calculate and display the student’s BMI (Body Mass Index) using the formula:
#BMI=weight (kg)(height (m))2BMI = \frac{weight\ (kg)}{(height\ (m))^2}BMI=(height (m))2weight (kg)​
#Then print:
#“Underweight” if BMI < 18.5


#“Normal weight” if 18.5 ≤ BMI < 25


#“Overweight” otherwise

#weight in kilograms divided by height in meters squared for metric units.

height=float(input("Enter you height"))
weight=float(input("Enter your weight"))
BMI=(weight/height**2)
if BMI<18.5:
    print("Under weight")
elif BMI>=18.5 and BMI<24.9:
    print("Normal weight")
elif BMI>=25 and BMI<=29.9 :
    print("Otherwise")
elif BMI>=30 and BMI<34.9:
    print("Obesity Class|")
elif BMI>=35 and BMI<39.9:
    print("Obesity Class||")
elif  BMI<=40:
    print("Obesity Class||| (Severe)")
else:
    print("You ain't human!")