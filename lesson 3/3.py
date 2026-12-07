'''
запросить цену закупки телефона и выдать следующую информацию.
	- цена продажи (+30% к цене закупке)
	- цена продажи со скидкой 5%
	- цена продажи со скидкой 10%
	- цена продажи со скидкой 15%
'''

purchase_phone_price = float(input('Цена закупки телефона: '))
sell_phone_price = purchase_phone_price * 1.3
discount_5per = sell_phone_price * 0.95
discount_10per = sell_phone_price * 0.90
discount_15per = sell_phone_price * 0.85

print(f'Цена продажи:  {sell_phone_price:.2f}\n'
      f'Цена продажи со скидкой 5%: {discount_5per:.2f}\n'
      f'Цена продажи со скидкой 10%: {discount_10per:.2f}\n'
      f'Цена продажи со скидкой 15%: {discount_15per:.2f}'
      )
