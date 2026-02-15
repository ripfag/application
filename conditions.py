def sum_of_numbers():
    summary = 0
    for number in range(1,101):
        if number % 2 == 0:
            summary += number

    print(summary)


def sqare_numbers():
    number = [number*number for number in range(1,10) if number % 2 != 0]
    print(number)


def negative_number():
    counter = 0
    while True:
        try:
            get_number = int(input("Введите число: "))
        except ValueError:
            print("Введите число!")
            continue
        if get_number < 0:
            break
        else:
            counter += 1

    print("Попыток ввода:", counter)


sum_of_numbers()
sqare_numbers()
negative_number()
