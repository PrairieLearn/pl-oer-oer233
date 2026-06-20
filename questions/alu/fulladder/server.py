from adderSpecification import *

def generate(data):
    data['params']['video_hash'] = 'TOppYqBjZNE'

    a, b, c, carry_bit, sum_bit = gen_question('full')

    data['params']['a'] = a
    data['params']['b'] = b
    data['params']['c'] = c

    data['correct_answers']['carry'] = str(carry_bit)
    data['correct_answers']['sum'] = str(sum_bit)
