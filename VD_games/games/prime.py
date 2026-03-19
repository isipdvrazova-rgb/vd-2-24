import random

DESCRIPTION = 'Ответь "yes", если число простое, и "no" — если нет.'


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def generate_round():
    number = random.randint(1, 30)
    question = str(number)
    correct = 'yes' if is_prime(number) else 'no'
    return question, correct
