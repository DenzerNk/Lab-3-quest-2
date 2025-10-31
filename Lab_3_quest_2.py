word1 = "Привіт"
word2 = "Прогрев"
result = ""
for letter in word1:
    if letter not in word2:
        result += letter
for letter in word2:
    if letter not in word1:
        result += letter
print("Перше слово:", word1)
print("Друге слово:", word2)
print("Літери,що є тільки в одному з них:", result)