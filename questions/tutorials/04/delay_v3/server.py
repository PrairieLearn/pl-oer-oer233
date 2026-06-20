from random import randint
from digital_logic.digitalLogic import *
from digital_logic.delay import *

def file(data):
    if data['filename'] == 'figure.png':
        return gen_circuit(data['params']['expression'], data['params']['num_vars'], data['params']['delay_values'])

def generate(data):
    # generate a number of terminals and a corresponding expression
    num_terminals = randint(2,3)
    expression = gen_expression(num_terminals, 1)

    # generate random delay values for the expression
    # intuition: we need some way of preserving the delay values from this function to the file function (above).
    # best to store it as a tree so that it can be easily parsed in parallel with the drawing function
    # the generation needs to be separate from the drawing function since we need some way of 
    # calculating the shortest/longest paths. we could return both from the drawing function, 
    # but then we'd again be forced to run gen_circuit (a really slow function) twice, 
    # plus we'd have to modify or duplicate even more existing code from digital logic.
    # TODO: this solution could definitely be improved
    delay_values = gen_delay_values(expression)

    # determine if path is from all inputs or just one
    from_name = 'all inputs' if randint(0,1) else 'one input'

    # if one, then pick that input and generate the shortest/longest paths
    if from_name == 'one input':
        i = randint(0, num_terminals-1)
        from_name = ['x','y','z'][i]

        minval = shortest_search(delay_values, from_name)
        maxval = longest_search(delay_values, from_name)

    else:
        minval = shortest_search(delay_values)
        maxval = longest_search(delay_values)

    # set params and correct answers
    data['params']['from'] = from_name

    data['params']['expression'] = expression
    data['params']['num_vars'] = num_terminals

    data['params']['delay_values'] = delay_values

    data['correct_answers']['minval'] = minval
    data['correct_answers']['maxval'] = maxval




