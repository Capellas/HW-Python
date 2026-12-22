"""
Запросить трижды ввод наименования товаров и их цену через пробел. 
"пример: 
>>>яблоко 10"
>>>груша 15
>>>малина 20
    
    - создать из введенных данных словарь где ключ это наименование, а цена значение
    - запросить имя товара, найти его в словаре, и вывести его цену, увеличенную на 15%. 
    - вывести сумму всех товаров

"""

cart = {}

first_product = input('Введите наименование первого товара и его цену через пробел: ').lower().split()
second_product = input('Введите наименование второго товара и его цену через пробел: ').lower().split()
third_product = input('Введите наименование третьего товара и его цену через пробел: ').lower().split()

cart[first_product[0]] = float(first_product[1])
cart[second_product[0]] = float(second_product[1])
cart[third_product[0]] = float(third_product[1])

search_product = cart.get(input('Какой товар Вы ищите?: ').lower())
increase_per = 0.15

finish_price = search_product * (1 + increase_per)
products_sum = sum(cart.values()) * (1 + increase_per)

print(f'Окончательная цена товара: {finish_price:.2f}\n'
      f'Сумма всех товаров: {sum(cart.values())}\n'
      f'Сумма всех товаров с наценкой: {products_sum:.2f}'
)
