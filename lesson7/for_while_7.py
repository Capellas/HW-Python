"""
Запросить любое число не менее 10. 
Вывести на экран сумму квадратов каждой цифры составляющей это число. 
Например: дано 236 => 2*2 + 3*3 + 6*6 = 49 

"""

number = input('Введите любое число >= 10: ')

if number.isdigit() and int(number) >= 10:
    sum_num = 0
    for digit in number:
        sum_num += int(digit) **2
    print(f'{number} => {sum_num}')
else:
    print('Ошибка: не соблюдено одно из условий')

