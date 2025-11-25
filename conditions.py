numbers = []
summary = 0
for number in range(1,101):
    if number % 2 == 0:
        numbers.append(number)
        summary += number

print(summary)


square_numbers = []
for number in range(1,10):
    if number % 2 != 0:
        square_numbers.append(number * number)

print(square_numbers)

counter = 0
while True:
    try:
        get_number = int(input("Введите число: "))
    except ValueError:
        print("Введите число!")
        continue
    if get_number < -0:
        break
    else:
        counter += 1

print("Попыток ввода:", counter)

