file = open("resource/words.txt", "r", encoding="utf-8")

words = []

for line in file:
    words.append(line.strip())

file.close()

alphabet = sorted(words)

file = open("resource/sorted_alphabetically.txt", "w", encoding="utf-8")

for word in alphabet:
    file.write(word + "\n")

file.close()

length = sorted(words, key=len)

file = open("resource/sorted_by_length.txt", "w", encoding="utf-8")

for word in length:
    file.write(word + "\n")

file.close()

reverse = sorted(words, reverse=True)

file = open("resource/sorted_reverse.txt", "w", encoding="utf-8")

for word in reverse:
    file.write(word + "\n")

file.close()

print("Сортировка завершена")