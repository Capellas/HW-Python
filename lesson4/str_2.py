'''
Программа должна запросить несколько цифр через пробел 
    - выдать их общую сумму
    - выдать максимальную цифру
    - выдать среднее арифметическое

'''

user_igitals = input('Введите несколько чисел через пробел: ')

digitals = list(map(float, user_igitals.split()))

summa = sum(digitals)
max_digt = max(digitals)
average = summa / len(digitals)

print(
      f'Общая сумма: {summa}\n'
      f'Максимальная цифра: {max_digt}\n'
      f'Среднее арифмитическое значение: {average}'
      )