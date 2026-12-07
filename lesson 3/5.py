'''
Запросить количество секунд. 
Вывести на экран время в формате ЧЧ:ММ:СС равное эти секундам.
Пример: 35457 -> 09:50:57
Сделать 2 варианта с форматной строкой и без.

'''

seconds = int(input('Введите количесто секунд: '))

hours = seconds // 3600
minutes = (seconds % 3600) // 60
finish_seconds = seconds % 60


print(f'{hours}:{minutes}:{finish_seconds}')
print(hours, minutes, finish_seconds, sep=':')