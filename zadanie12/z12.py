print("А-1")
def power(x, n):
    if n == 0:
        return 1
    return x * power(x, n - 1)

def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

x = int(input("Введите x: "))
n = int(input("Введите n: "))
result = power(x, n) / factorial(n)
print("Результат:", result)


print("\nА-2")
def ost(a, b):
    if a < b:
        return a
    return ost(a - b, b)

a = int(input("Введите a: "))
b = int(input("Введите b: "))
print("Остаток от деления =", ost(a, b))


print("\nА-3")
def reverse_num(n):
    print(n % 10, end="")
    if n // 10 != 0:
        reverse_num(n // 10)

n = int(input("Введите число: "))
print("Число в обратном порядке: ", end="")
reverse_num(n)
print()


print("\nА-4")
def sum_digits(n):
    if n == 0:
        return 0
    return (n % 10) + sum_digits(n // 10)

n = int(input("Введите число: "))
print("Сумма цифр числа =", sum_digits(n))


print("\nА-5")
def print_digits_reverse(n):
    if n > 0:
        print(n % 10, end=" ")
        print_digits_reverse(n // 10)

n = int(input("Введите число: "))
print("Цифры в обратном порядке: ", end="")
print_digits_reverse(n)
print()


print("\nА-6")
def pr_num(n, div=2):
    if n < 2:
        return False
    if div * div > n:
        return True
    if n % div == 0:
        return False
    return pr_num(n, div + 1)

n = int(input("Введите число: "))
if pr_num(n):
    print("YES")
else:
    print("NO")


print("\nА-7")
def print_range(a, b):
    print(a, end=" ")
    if a == b:
        return
    if a < b:
        print_range(a + 1, b)
    else:
        print_range(a - 1, b)

a = int(input("Введите A: "))
b = int(input("Введите B: "))
print("Числа от", a, "до", b, ": ", end="")
print_range(a, b)
print()



print("\nБ-1")
def find_max():
    num = int(input("Введите число (0 для завершения): "))
    if num == 0:
        return 0
    next_max = find_max()
    return max(num, next_max)

print("Максимальное число в последовательности:", find_max())


print("\nБ-2")
def find_second_max():
    num = int(input("Введите число (0 для завершения): "))
    if num == 0:
        return (0, 0)
    m1, m2 = find_second_max()
    if num > m1:
        return (num, m1)
    elif num > m2:
        return (m1, num)
    else:
        return (m1, m2)

_, second_max = find_second_max()
print("Второй по величине элемент:", second_max)

print("\nБ-3")
def print_odd():
    num = int(input("Введите число (0 для завершения): "))
    if num == 0:
        return 0
    count = print_odd()
    if count % 2 == 0:
        print(num, end=" ")
    return count + 1

print_odd()
print()

print("\nБ-4")
def pr_num(n, div=2):
    if n < 2:
        return False
    if div * div > n:
        return True
    if n % div == 0:
        return False
    return pr_num(n, div + 1)

n = int(input("Введите число: "))
if pr_num(n):
    print("YES")
else:
    print("NO")