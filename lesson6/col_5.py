"""
Запросить фразу 
    - вывести на экран количество уникальных символов
    - вывести на экран количество уникальных слов
    -* вывести символ который встречался чаще всего

"""

phrase = input('Введите фразу: ')

unique_sym = set(phrase.replace(' ', ''))

words = phrase.split()
unique_words = set(words)

most_common_sym = max(unique_sym, key=phrase.count)

print(f'Количество уникальных символов: {len(unique_sym)}')
print(f'Количество уникальных слов: {len(unique_words)}')
print(f'Самый частый символ: {most_common_sym}')

