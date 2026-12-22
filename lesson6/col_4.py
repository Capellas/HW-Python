'''
Буква "a" стоит 10 очков, "b" - 20, "c" - 30, "d" - 40
Запросить кодовою фразу из пяти символов используя только a, b, c, d.
Вывести на экран общее количество очков введенной фразы.

'''

points = {'a': 10, 'b': 20, 'c': 30, 'd': 40}

phrase = input('Введите кодовую фразу из 5 символов, использую только буквы a, b, c, d: ').lower()

if len(phrase) == 5 and set(phrase) <= set('abcd'):
    sum_points = 0
    sum_points += points.get(phrase[0])
    sum_points += points.get(phrase[1])
    sum_points += points.get(phrase[2])
    sum_points += points.get(phrase[3])
    sum_points += points.get(phrase[4])
    print('Общая сумма очков: ', sum_points)
else:
    print('Фраза не соответствует одному из условий')

