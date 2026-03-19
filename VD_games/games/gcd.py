import random
import math

DESCRIPTION = 'Найди наибольший общий делитель чисел.'


def generate_round():
    num1 = random.randint(1, 30)
    num2 = random.randint(1, 30)
    question = f'{num1} {num2}'
    correct = str(math.gcd(num1, num2))
    return question, correct

