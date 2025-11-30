a = 1
b = 2
if a < b:
    print ("a is less than b")
    print ("a is definitely less than b")
print ("Not sure if a is less than B")  
c = 5
d = 4
if c <d:
    print ("c is less than d")
else: 
    print ("c is not less than d")
    print ("I don't think c is less than d")
print ("outside the if block" )
name = "erwan"
height_m = 2
weight_kg = 68

bmi = weight_kg / (height_m ** 2)
print ("bmi: ")
print (bmi)
if bmi< 25:
     print (name)
     print ("is not overweight")
else:
    print (name)
    primt ("is overweight")
# bmi calculator
name1 = "erwan"
height_m1 = 2
weight_kg1 = 68

name2 = "kelvin"
height_m2 = 1.8
weight_kg2 = 58


name3 = "andy"
height_m3 = 2.5
height_kg3 = 78
def bmi_calculator (name, height_m, weight_kg):
    bmi = weight_kg / (height_m ** 2)
    print("bmi: ")
    print(bmi)
    if bmi < 25:
        return name + " not overweight"
    else:
        return name + " is overweight"
result1 = bmi_calculator(name1, height_m1, weight_kg1)
result2 = bmi_calculator(name2, height_m2, weight_kg2)
result3 = bmi_calculator(name3, height_m3, weight_kg3)

