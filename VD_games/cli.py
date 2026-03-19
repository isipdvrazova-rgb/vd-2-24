import prompt

def welcome_user():
    print('Добро пожаловать в VD Games!')
    name = prompt.string('Как тебя зовут? ')
    print(f'Привет, {name}!')
    return name
