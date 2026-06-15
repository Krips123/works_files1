word = input("Введите слово: ")

file = open("resource/text.txt", "r", encoding="utf-8")

count = 0
line_numbers = []

number = 0

for line in file:
    number = number + 1

    words = line.split()

    found = False

    for w in words:
        if w.lower() == word.lower():
            count = count + 1
            found = True

    if found:
        line_numbers.append(number)

file.close()

result = open("resource/search_results.txt", "w", encoding="utf-8")

if count > 0:
    result.write("Слово найдено\n")
    result.write("Количество: " + str(count) + "\n")
    result.write("Строки: " + str(line_numbers))
else:
    result.write("Слово не найдено")

result.close()

print("Поиск завершен")