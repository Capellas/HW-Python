'''
Дан произвольный список из 5 элементов. 
     - Поменять местами 1ый и последний элемент
     - удалить и вывести на печать третий элемент
'''

farmer_list = ['goats', 'cows', 'rabbits', 'chickens', 'puppies']

farmer_list[0], farmer_list[-1] = farmer_list[-1], farmer_list[0]

print(f'Поменяли местами: {farmer_list}')
print('Удалили 3-й элемент: ', farmer_list.pop(2))
