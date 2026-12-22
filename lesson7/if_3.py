'''
Запросить 3 числа. Вывести наибольшее  из них. Решить используя if.
'''

digit1 = float(input('Введите первое число: '))
digit2 = float(input('Введите второе число: '))
digit3 = float(input('Введите третье число: '))

if digit1 >= digit2 and digit1 >= digit3:
    print(f'Наибольшее число: {digit1}')
elif digit2 >= digit1 and digit2 >= digit3:
    print(f'Наибольшее число: {digit2}')
elif digit3 >= digit1 and digit3 >= digit2:
    print(f'Наибольшее число: {digit3}')