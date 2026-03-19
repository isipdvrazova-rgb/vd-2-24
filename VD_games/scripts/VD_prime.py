import random
from VD_games.cli import welcome_user


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def play_prime():
    name = welcome_user()
    print('Ответь "yes", если число простое, и "no" — если нет.')

    correct_answers = 0
    rounds_to_win = 3

    while correct_answers < rounds_to_win:
        number = random.randint(1, 30)
        print(f'Вопрос: {number}')
        answer = input('Твой ответ: ').strip().lower()

        correct = 'yes' if is_prime(number) else 'no'

        if answer == correct:
            print('Верно!')
            correct_answers += 1
        else:
            print(f"'{answer}' — неверно. Правильный ответ: '{correct}'.")
            print(f'Попробуй ещё раз, {name}!')
            return

    print(f'Поздравляю, {name}!')


def main():
    play_prime()


if __name__ == '__main__':
    main()
