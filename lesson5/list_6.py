'''

Дан список:
[1, 1, 2, 3, 21, 8, 13, 21, 34, 55, 89]
вывести на экран:
    - минимальное значение
    - максимальное значение
    - сумму всех элементов
    - список только элементов с нечетным индексом
    
'''

digitals_list = [1, 1, 2, 3, 21, 8, 13, 21, 34, 55, 89]

min_digital = min(digitals_list)
max_digital = max(digitals_list)
sum_digitals = sum(digitals_list)
odd_digitals = digitals_list[1::2]

print(
      f'Минимальное значение: {min_digital}\n'
      f'Максимальное значение: {max_digital}\n'
      f'Сумма всех элементов: {sum_digitals}\n'
      f'Список элементов с нечетным индексом: {odd_digitals}'
      )