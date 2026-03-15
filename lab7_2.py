import random

name = input("Введіть ім'я: ")
surname = input("Введіть прізвище: ")

n = len(name)      
m = len(surname)   

matrix = []
for i in range(m):
    row = []
    for j in range(n):
        row.append(random.uniform(-10, 10)) 
    matrix.append(row)

print("Матриця:")
for row in matrix:
    print(row)

result = []
for i in range(m):
    if i % 2 == 0:  
        s = 0
        for j in range(n):
            s += matrix[i][j]
        result.append(s)

print(f"Сума елементів парних рядків: {result}")