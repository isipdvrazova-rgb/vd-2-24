import random

DESCRIPTION = 'Ответь "yes", если число чётное, и "no" — если нет.'


def generate_round():
    number = random.randint(1, 100)
    question = str(number)
    correct = 'yes' if number % 2 == 0 else 'no'
    return question, correct
