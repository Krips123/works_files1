file = open("resource/input.txt", "r", encoding="utf-8")

lines = file.readlines()

file.close()

line_count = 0
word_count = 0

for line in lines:
    line_count = line_count + 1

    words = line.split()

    for word in words:
        word_count = word_count + 1

result = open("resource/statistics.txt", "w", encoding="utf-8")

result.write("Количество строк: " + str(line_count) + "\n")
result.write("Количество слов: " + str(word_count))

result.close()

print("Готово")