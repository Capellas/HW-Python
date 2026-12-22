"""
Запросить у учителя оценки ученика по одной до тех пор пока он не введет 0. 
Выдать средний бал ученика.

"""

grade_sum = 0
grade_amount = 0

grade = int(input('Введите оценку ученика (0 — завершить): '))

while grade != 0:
    grade_sum += grade
    grade_amount += 1
    grade = int(input('Введите оценку (0 — завершить): '))

if grade_amount > 0:
    average_grade = grade_sum/ grade_amount
    print(f'Средний балл ученика: {average_grade:.2f}')
else:
    print('Оценки не были введены')