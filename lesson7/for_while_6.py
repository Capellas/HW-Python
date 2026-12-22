"""
1. Запросить у пользователей имя и отзыв о магазине. 
Программа должна запрашивать данные пока не введено слово "stop". 
Все данные сложить в словарь.
    -распечатать количество отзывов
    -распечатать отдельно имена пользователей
    -распечатать отдельно отзывы

"""

reviews = {}

while True:
    user_name = input('Введите имя (или "stop" для завершения): ')
    if user_name.lower() == 'stop':
        break

    review = input('Введите отзыв: ')
    if review.lower() == 'stop':
        break
    
    reviews[user_name] = review

print(f'Количество отзывов: {len(reviews)}')
print('-----------------------------')
print('Имена пользователей: ')
for user_name in reviews.keys():
    print(user_name)
print('-----------------------------')
print('Отзывы: ')
for review in reviews.values():
    print(review)