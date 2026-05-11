strings = "helper"
vowels = "aeioi"
position = -1

for letters in range(len(strings)):
    if strings[letters] in vowels:
        position = letters
        break

print("Position of first vowel:", position)


