from adderSpecification import *

def generate(data):
    data['params']['video_hash'] = 'TOppYqBjZNE'

    a, b, c, carry_bit, sum_bit = gen_question('half')

    data['params']['a'] = a
    data['params']['b'] = b

    data['correct_answers']['carry'] = str(carry_bit)
    data['correct_answers']['sum'] = str(sum_bit)