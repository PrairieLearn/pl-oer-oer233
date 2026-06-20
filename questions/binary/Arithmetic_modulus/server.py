from binaryAddition import get_decimal_addition_problem
from random import choice
from random import randint

def generate(data):
    # set these values!
    num_bits =  choice([4, 6, 8])# number of bits
    representation = randint(0, 1)
    rep_choices = ['unsigned', "two's complement"]
    binary_type = rep_choices[representation]

    data['params']['num_bits'] = num_bits
    data['params']['binary_type'] = binary_type

    if representation == 0:
        output_value = randint(0,2**(num_bits + 1) - 1)
        mod_value = output_value % 2**num_bits

        if  mod_value == output_value:
            data['params']['yes_overflow'] = 'false'
            data['params']['no_overflow'] = 'true'
            feedback = f'<p>The stored value is {output_value} mod $2^{num_bits}$ = {mod_value} with no overflow</p><p>{output_value} mod $2^{num_bits}$ == {output_value}, so we know that overflow did not occur.</p>'
        else:
            data['params']['yes_overflow'] = 'true'
            data['params']['no_overflow'] = 'false'
            feedback = f'<p>The stored value is {output_value} mod $2^{num_bits}$ = {mod_value} with overflow</p><p>{output_value} mod $2^{num_bits}$ != {output_value}, so we know that overflow occured.</p>'
    else:
        output_value = randint(-2**num_bits + 1, 2**num_bits - 1)
        max_range = (2**(num_bits - 1) - 1)
        min_range = -(2**(num_bits - 1))
        if output_value <= max_range and output_value >= min_range:
            data['params']['yes_overflow'] = 'false'
            data['params']['no_overflow'] = 'true'
            mod_value = output_value
            feedback = f'<p>The stored value is {mod_value} with no overflow</p><p>Because -$2^{num_bits - 1}$ &lt; {output_value} &lt; $2^{num_bits - 1}$ - 1, we know that overflow did not occur and the stored value matches the expected result.</p>'
        else:
            data['params']['yes_overflow'] = 'true'
            data['params']['no_overflow'] = 'false'
            if output_value > max_range:
                mod_value = output_value - 2**num_bits
                feedback = f'<p>The stored value is {mod_value} with overflow</p><p>Because {output_value} &gt; $2^{num_bits - 1}$ - 1, we know that overflow occurred and the stored value would be {output_value} - $2^{num_bits}$.</p>'
            else:
                mod_value = output_value + 2**num_bits
                feedback = f'<p>The stored value is {mod_value} with overflow</p><p>Because {output_value} &lt; $-2^{num_bits - 1}$, we know that overflow occurred and the stored value would be {output_value} + $2^{num_bits}$.</p>'

    data['params']['output_value'] = output_value

    data['correct_answers']['mod_value'] = mod_value

    data['params']['feedback'] = feedback
