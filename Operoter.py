a = int(input("Enter a number: "))
b = int(input("Enter another number: "))

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)
print(a ** b)
print(a // b)


#Assigment Opperatior
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))


b += a
print(b)

b -= a
print(b)

b *= a
print(b)

b /= a
print(b)

b %= a
print(b)

b **= a
print(b)

b //= a
print(b)

a = a + b
print(a)

#Logical Opperatior
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
#a=true
#b=false
print(a and b)
print(a or b)
print(not a)

#Bitwise Opperatior
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
#Example: &
#0101
#0011
#0001=1

#Example: |
#0101
#0011
#0111=7

print(a & b)
print(a | b)

#Membership Operator
a = int(input("Enter a number: "))  
b =[1, 2, 3, 4, ]

print(a in b)
print(a not in b)
