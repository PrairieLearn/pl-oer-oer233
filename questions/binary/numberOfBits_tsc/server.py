from random import randint

def generate(data):
    # converted from js to python from questions/numberOfBits/server.js
    # user defined constants

    minlength = 3
    maxlength = 10
    typer = 'a two\'s complement'
    video = 'vQBsdOtlSbI'

    # generating corresponding values

    length = randint(minlength, maxlength)
    minnum = 2 ** (length - 1)
    maxnum = 2 ** length - 1

    qval = randint(minnum, maxnum)

    if typer == 'a two\'s complement':
        qval //= 2
    
        if randint(0,1):
            qval = - (qval + 1)
    
    data['params']['qValue'] = qval
    data['params']['qSecondStatement'] = typer
    data['params']['video'] = video
    data['correct_answers']['numdigits'] = length

    return data