from VD_games.cli import welcome_user


def run_game(game_module):
    name = welcome_user()
    print(game_module.DESCRIPTION)

    rounds_to_win = 3
    correct_answers = 0

    while correct_answers < rounds_to_win:
        question, correct_answer = game_module.generate_round()
        print(f'Вопрос: {question}')
        user_answer = input('Твой ответ: ').strip()

        if user_answer == correct_answer:
            print('Верно!')
            correct_answers += 1
        else:
            print(f"'{user_answer}' - неверно.")
            print(f"Правильный ответ: '{correct_answer}'.")
            print(f'Попробуй ещё раз, {name}!')
            return

    print(f'Поздравляю, {name}!')
