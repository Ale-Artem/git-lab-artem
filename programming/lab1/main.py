from math import *


p = int(input())
y = int(input())
e = e

k = log(p ** 2 + y ** 3) + e ** p
print(f"Первое задание ответ {k}")

d = int(input())
y = int(input())

f = log(d) + (((3.5 * d ** 2) + 1) / cos(2 * y))
print(f"Второе задание ответ {f}")

x = 100
a = int(input())
b = int(input())

y = x * a ** 3 + b ** 2
a = abs(log(x))
b = e ** 2 * x + a * x
print(f"Третье задание ответ\n{y}\n{a}\n{b} ")

x = 16.55
y = -2.75
z = 0.15

a = (10 * (x ** (1/3) + x ** (y + 2)) ** (1/2))
b = (asin(z) ** 2 + abs(x + y))
print(f"Четвертое задание ответ\n{a}\n{b} ")