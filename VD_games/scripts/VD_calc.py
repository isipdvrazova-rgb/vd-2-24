import random
from VD_games.cli import welcome_user

def calculate(num1, num2, operation):
    if operation == '+':
        return str(num1 + num2)
    elif operation == '-':
        return str(num1 - num2)
    else:
        return str(num1 * num2)

def play_calc():
    name = welcome_user()
    print('Что получится в результате?')

    correct_answers = 0
    rounds_to_win = 3

    while correct_answers < rounds_to_win:
        num1 = random.randint(1, 20)
        num2 = random.randint(1, 20)
        operation = random.choice(['+', '-', '*'])

        print(f'Вопрос: {num1} {operation} {num2}')
        answer = input('Твой ответ: ').strip()

        correct = calculate(num1, num2, operation)

        if answer == correct:
            print('Верно!')
            correct_answers += 1
        else:
            print(f"'{answer}' — неверно. Правильный ответ: '{correct}'.")
            print(f'Попробуй ещё раз, {name}!')
            return

    print(f'Поздравляю, {name}!')


def main():
    play_calc()


if __name__ == '__main__':
    main()
