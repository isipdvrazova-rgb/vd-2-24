import random

DESCRIPTION = 'Какое число пропущено в прогрессии?'


def generate_round():
    start = random.randint(1, 10)
    step = random.randint(2, 5)
    length = random.randint(5, 10)
    hidden_index = random.randint(0, length - 1)

    progression = []
    for i in range(length):
        value = start + i * step
        progression.append(str(value))

    correct_answer = progression[hidden_index]
    progression[hidden_index] = '..'
    question = ' '.join(progression)

    return question, correct_answer
