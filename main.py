
import os

def main():
    pass

def game():
    word = "test"
    word_secure = [""] len(word)
    enabled = True
    letter = ""
    counter = 6

    while enabled:
        os.system("cls" if os.name == "nt" else "clear")

        print(f"Осталось {counter} попыток.")
        print(' '.join(word_secure))

        letter = input("Введите букву: ").lower()

        if len(letter) != 1 or not letter.isalpha():
            input("Введите только одну букву! Нажмите Enter...")
            continue

        if letter in word:
            for i in range(len(word)):
                if word[i] == letter:
                    word_secure[i] = letter
        else:
            counter -= 1

        if "*" not in word_secure:
            os.system("cls" if os.name == "nt" else "clear")
            print(f"Победа! Загаданное слово: {word}")
            enabled = False

        elif counter <= 0:
            os.system("cls" if os.name == "nt" else "clear")
            print(f"Вы проиграли! Загаданное слово: {word}")
            enabled = False

game()