"""
дан словарь
d = {'one':11, 'two':22, 'hello':'python', True:False}
запросить номер элемента и удалить его из словаря с помощью del.

"""

d = {'one':11, 'two':22, 'hello':'python', True:False}

num = int(input('Введите номер элемента для удаления (1-4): '))

keys_list = list(d.keys())

if 0 < num <= len(keys_list):
    key_del = keys_list[num - 1]
    del d[key_del]
    print(
      f'Элемент {num} удален\n'
      f'Результат: {d}'
)
else:
    print('Некорректный номер элемента')