import random

DESCRIPTION = 'Что получится в результате?'


def generate_round():
    num1 = random.randint(1, 20)
    num2 = random.randint(1, 20)
    operation = random.choice(['+', '-', '*'])

    if operation == '+':
        correct = str(num1 + num2)
    elif operation == '-':
        correct = str(num1 - num2)
    else:
        correct = str(num1 * num2)

    question = f'{num1} {operation} {num2}'
    return question, correct
