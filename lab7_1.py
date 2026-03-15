import random

lenA = int(input("Вкажіть довжину першого списку: "))
lenB = int(input("Вкажіть довжину другого масиву: "))

listA = random.sample(range(-10, 11), lenA)
listB = random.sample(range(-10, 11), lenB)

print(f"Перший список: {listA}")
print(f"Другий список: {listB}")

unique_numbers = []
for x in listA:
    if x not in listB:
        unique_numbers.append(x)

min_number = min(unique_numbers)

print(f"Найменше число з першого списку, якого немає у другому: {min_number}")