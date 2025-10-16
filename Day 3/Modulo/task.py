#Modulo

#print(10 % 3) example, remaining 1 and is off

num = int(input("Pick and number, I will take you if the remainer if even or odd: "))

divider = num % 2

if divider == 0:
    print("It's even!")
else:
    print("It's odd!")