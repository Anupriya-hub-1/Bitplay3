a = 56
b = 12

#part1 swap using addition and subtraction
print("Before: a=", a," b=", b)
a=a+b
b=a-b
a=a-b
print("Swapped: a=", a, " b=", b)

#part2 swap using XOR
a = 56
b= 12

a = a ^ b
b = a ^ b
a = a ^ b

print("XOR swap: a=", a, " b=", b)

#part3 left shift doubles the numbers each time
print("Left shift:")
print(" 3 << 1 =", 3 << 1)
print(" 3 << 2 =", 3 << 2)
print(" 3 << 3 =", 3 << 3)
print(" 3 << 4 =", 3 << 4)
print(" 3 << 5 =", 3 << 5)

#part 4 (a < 0) ^ (b < 0)
print((50 < 0) ^ (2 < 0))
print((-50 < 0) ^ (2 < 0))
print((50 < 0) ^ (-2 < 0))
print((-50 < 0) ^ (-2 < 0))

#part 4.1 divide without /
def divide(a, b):
    negative = (a<0) ^ (b<0)
    a = abs(a)
    b = abs(b)
    count = 0
    while a >= b:
        a = a-b
        count = count + 1
    if negative:
        count = -count
    return count

print("Divide without /:")
print(" 50 / 2 =", divide(50, 2))
print(" 72 / 3 =", divide(72, 3))
print(" -50 / 2 =", divide(-50, 2))
print(" 50 / -2 =", divide(50, -2))