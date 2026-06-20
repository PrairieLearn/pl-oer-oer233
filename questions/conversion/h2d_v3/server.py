from numberRepresentation import gen_conversion_question

def generate(data):
    from_value, to_value, from_length, to_length = gen_conversion_question(6, 'Hex', 'Dec')

    data['params']['convert_from_value'] = from_value
    data['params']['num_digits'] = from_length
    data['correct_answers']['conversion_answer'] = to_value