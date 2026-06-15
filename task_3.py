result = open("resource/combined.txt", "w", encoding="utf-8")

file1 = open("resource/file1.txt", "r", encoding="utf-8")
result.write("----- ФАЙЛ 1 -----\n")
result.write(file1.read())
result.write("\n\n")
file1.close()

file2 = open("resource/file2.txt", "r", encoding="utf-8")
result.write("----- ФАЙЛ 2 -----\n")
result.write(file2.read())
result.write("\n\n")
file2.close()

file3 = open("resource/file3.txt", "r", encoding="utf-8")
result.write("----- ФАЙЛ 3 -----\n")
result.write(file3.read())
result.write("\n")
file3.close()

result.close()

print("Файлы объединены")