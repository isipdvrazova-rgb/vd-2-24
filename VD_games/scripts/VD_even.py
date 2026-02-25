import random
from VD_games.cli import welcome_user


def is_even(number):
    return number % 2 == 0


def play_even():
    name = welcome_user()
    print('Отвечай "yes", если число чётное, и "no" — если нечётное.')

    correct_answers = 0
    rounds_to_win = 3

    while correct_answers < rounds_to_win:
        number = random.randint(1, 100)
        print(f'Вопрос: {number}')
        answer = input('Твой ответ: ').strip().lower()

        correct_answer = 'yes' if is_even(number) else 'no'

        if answer == correct_answer:
            print('Верно!')
            correct_answers += 1
        else:
            print(f"'{answer}' — неверно.")
            print(f"Попробуй ещё раз, {name}!")
            return

    print(f'Поздравляю, {name}!')


def main():
    play_even()


if __name__ == '__main__':
    main()
