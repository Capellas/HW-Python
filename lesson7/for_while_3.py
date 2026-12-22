'''
Запросить любое число. Заменить каждую цифру этого числа буквой, 
у которой номер в алфавите равен этой цифре. 
Алфавит считаем от 0. a-0, b-1, c-3 и т.д.
Например: 13520 -> bdfca.
'''

user_number = input('Введите любое число: ')

alphabet = 'abcdefghijklmnopqrstuvwxyz'

dig_to_word = ''

if user_number.isdigit():
    for digit in user_number:
        index = int(digit)
        dig_to_word += alphabet[index]
    print(dig_to_word)
else:
    print('Ошибка: нужно ввести только цифры (без букв, пробелов и спец.символов)')