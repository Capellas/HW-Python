'''
Запросить 3 раза строку из нескольких чисел через пробел
    - вывести все уникальные числа по возрастанию
    - вывести числа которые есть в каждой строке
    -* вывести числа которые есть только в одной из трех строк
    
    выполнить без циклов и условий
    
    пример:
    >>> 1 2 11 22
    >>> 1 2 22 33
    >>> 1 2 33 44


    1) 1 2 11 22 33 44
    2) 1 2
    3) 11 44
    
'''

str1 = set(map(int, input('Введите числа через пробел (строка 1): ').split()))
str2 = set(map(int, input('Введите числа через пробел (строка 2): ').split()))
str3 = set(map(int, input('Введите числа через пробел (строка 3): ').split()))

unique_digitals = sorted(str1 | str2 | str3)
print('1)', *unique_digitals)

common_digitals = str1 & str2 & str3
print('2)', *sorted(common_digitals))

only_one = (str1 - str2 - str3) | (str2 - str1 - str3) | (str3 - str1 - str2)
print('3)', *sorted(only_one))