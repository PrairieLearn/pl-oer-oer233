from random import randint

def generate(data):
    # translated from javascript to python from questions/maxOfBits/server.js

    # user set parameters
    minlength = 3
    maxlength = 10
    typer = "two's complement"
    positive = False
    video = '9VeLH3hNoq0'

    # calculated values
    length = randint(minlength, maxlength)
    maxnum = 2 ** length - 1

    if typer == "two's complement":
        maxnum //= 2

        if not positive:
            maxnum = - (maxnum + 1)

    data['params']['positive'] = 'positive' if positive else 'negative'
    data['params']['qValue'] = length
    data['params']['typer'] = typer
    data['params']['video'] = video

    data['correct_answers']['largest'] = maxnum