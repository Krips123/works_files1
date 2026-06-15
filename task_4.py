file = open("resource/secret.txt", "r", encoding="utf-8")

text = file.read()

file.close()

encrypted = ""

for symbol in text:
    encrypted = encrypted + chr(ord(symbol) + 3)

file = open("resource/encrypted.txt", "w", encoding="utf-8")

file.write(encrypted)

file.close()

file = open("resource/encrypted.txt", "r", encoding="utf-8")

encrypted = file.read()

file.close()

decrypted = ""

for symbol in encrypted:
    decrypted = decrypted + chr(ord(symbol) - 3)

file = open("resource/decrypted.txt", "w", encoding="utf-8")

file.write(decrypted)

file.close()

print("Шифрование завершено")