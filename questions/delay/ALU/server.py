from random import randint, choice

def generate(data):
    # converted to python from js based on questions/delayALU/server.js

    inputs = ['A<sub>i</sub>', 'B<sub>i</sub>', 'c<sub>in</sub>', 'control[0]', 'control[1]', 'control[2]']
    outputs = ['out<sub>i</sub>', 'c<sub>out</sub>']
    out_to_ins = out_to_ins = {'out<sub>i</sub>': [0, 1, 2, 3, 4, 5], 'c<sub>out</sub>': [0, 1, 2, 3]}

    out_index = randint(0,1)
    output_name = outputs[out_index]

    in_index = choice(out_to_ins[output_name])
    input_name = inputs[in_index]

    gate_delay = randint(0,5) + 5
    xor_delay = gate_delay + randint(0,3)

    # setting params
    data['params']['from'] = input_name
    data['params']['to'] = output_name
    data['params']['xor'] = xor_delay
    data['params']['FA_AB_sum'] = 2*xor_delay + randint(0, 2)
    data['params']['FA_cin_sum'] = xor_delay + randint(0, 2)
    data['params']['FA_AB_cout'] = xor_delay + 2*gate_delay + randint(0, 2)
    data['params']['FA_cin_cout'] = 2*gate_delay + randint(0, 2)
    data['params']['LU_AB_out'] = 3*gate_delay + randint(0, 2)
    data['params']['LU_R_out'] = gate_delay + randint(0, 2) + randint(0, 5)
    data['params']['mux_AB_out'] = 2*gate_delay + randint(0, 2)
    data['params']['mux_R_out'] = gate_delay + randint(0, 2) + randint(0, 5)

    # calculating correct answer
    delays = {}

    delays['out<sub>i</sub>'] = {
	    'A<sub>i</sub>': data['params']['mux_AB_out'] + max(data['params']['FA_AB_sum'], data['params']['LU_AB_out']), 
  	    'B<sub>i</sub>': data['params']['mux_AB_out'] + max(data['params']['FA_AB_sum'] + data['params']['xor'], data['params']['LU_AB_out']), 
	    'c<sub>in</sub>': data['params']['mux_AB_out'] + data['params']['FA_cin_sum'],
	    'control[0]': data['params']['mux_AB_out'] + max(data['params']['FA_AB_sum'] + data['params']['xor'], data['params']['LU_R_out']), 
	    'control[1]': data['params']['mux_AB_out'] + data['params']['LU_R_out'], 
	    'control[2]': data['params']['mux_R_out']
    }

    delays['c<sub>out</sub>'] = {
	    'A<sub>i</sub>': data['params']['FA_AB_cout'],
  	    'B<sub>i</sub>': data['params']['FA_AB_cout'] + data['params']['xor'],
	    'c<sub>in</sub>': data['params']['FA_cin_cout'],
	    'control[0]': data['params']['FA_AB_cout'] + data['params']['xor']
    }

    data['correct_answers']['maxdelay'] = delays[output_name][input_name]

    data['params']['video'] = 'IX4aK7Buv_Y'