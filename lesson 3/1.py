'''
запросить у пользователя три значения присвоить их в разные переменные 
и  выведите одной функцией print в след вариантах:
	- одна строку через пробел 
	- одну строку через " : "
	- три строки начиная с дефиса
'''

user_surname = input('Какая у тебя фамилия: ')
user_name = input('Как твое имя?: ')
user_age = input('Сколько тебе лет?: ')

print(user_surname, user_name, user_age)
print(f'{user_surname} : {user_name} : {user_age}')
print(f'- {user_surname}\n- {user_name}\n- {user_age}')





