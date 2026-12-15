'''
Запросить по очереди у пользователя 5 имен. Добавить все в список. 
Отсортировать. 
Вывести на экран.
Вывести True при наличии в списке имени 'Вася'
'''

names = []

names.append(input('Введите первое имя: ').lower())
names.append(input('Введите второе имя: ').lower())
names.append(input('Введите третье имя: ').lower())
names.append(input('Введите четвертое имя: ').lower())
names.append(input('Введите пятое имя: ').lower())

names.sort()
print(names)
print('Есть ли в списке Вася? ', 'вася' in names)
