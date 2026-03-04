import random
import math
from VD_games.cli import welcome_user


def find_gcd(a, b):
    return math.gcd(a, b)


def play_gcd():
    name = welcome_user()
    print('Найди наибольший общий делитель чисел.')

    correct_answers = 0
    rounds_to_win = 3

    while correct_answers < rounds_to_win:
        num1 = random.randint(1, 30)
        num2 = random.randint(1, 30)
        print(f'Вопрос: {num1} {num2}')
        answer = input('Твой ответ: ').strip()

        correct = str(find_gcd(num1, num2))

        if answer == correct:
            print('Верно!')
            correct_answers += 1
        else:
            print(f"'{answer}' — неверно. Правильный ответ: '{correct}'.")
            print(f'Попробуй ещё раз, {name}!')
            return

    print(f'Поздравляю, {name}!')


def main():
    play_gcd()


if __name__ == '__main__':
    main()
