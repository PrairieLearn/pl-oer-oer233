from numberRepresentation import gen_conversion_question

def generate(data):
    from_value, to_value, from_length, to_length = gen_conversion_question(8, 'Hex', 'UnsB')

    data['params']['convert_from_value'] = from_value
    data['params']['from_num_digits'] = from_length
    data['params']['to_num_digits'] = to_length
    data['correct_answers']['conversion_answer'] = to_value