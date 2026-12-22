"""
Запросить у пользователя год рождения и в соответствии с его возрастом 
охарактеризовать пользователя - 
ребенок, подросток, юноша, в расцвете сил, пожилой, старик.
"""


user_birth_year = int(input('Введите свой год рождения: '))
current_year = int(input('Введите текущий год: '))
user_age = current_year - user_birth_year

if user_age < 0 or user_age > 120:
    print('Ошибка: некорректный год рождения')
elif user_age < 12:
    print('Ребенок')
elif user_age < 18:
    print('Подросток')
elif user_age < 25:
    print('Юноша')
elif user_age < 60:
    print('В расцвете сил')
elif user_age < 80:
    print('Пожилой')
else:
    print('Старик')