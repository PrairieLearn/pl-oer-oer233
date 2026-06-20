import random

def generate(data):
    facts = {
        'ipc': "The program executes {} instructions per cycle on average.", 
        'cpi': "When the program executes, each instruction takes {} cycles on average.", 
        'instructions': "The program executes {} dynamic instructions during its execution.", 
        'cycles': "The program takes {} cycles to execute.", 
        'period': "The processor clock period is {}.", 
        'frequency': "The processor runs at {}."
    }

    templates = [
                    {'freq': 1.0, 'facts': ["ipc", "instructions", "period"], 'valid': True}, 
                    {'freq': 1.0, 'facts': ["cpi", "instructions", "period"], 'valid': True}, 
                    {'freq': 1.0, 'facts': ["ipc", "instructions", "frequency"], 'valid': True}, 
                    {'freq': 1.0, 'facts': ["cpi", "instructions", "frequency"], 'valid': True}, 
                    {'freq': 0.6, 'facts': ["ipc", "cycles", "period"], 'valid': True}, 
                    {'freq': 0.6, 'facts': ["cpi", "cycles", "period"], 'valid': True}, 
                    {'freq': 0.6, 'facts': ["ipc", "cycles", "frequency"], 'valid': True}, 
                    {'freq': 0.6, 'facts': ["cpi", "cycles", "frequency"], 'valid': True}, 
                    {'freq': 0.6, 'facts': ["cycles", "period"], 'valid': True}, 
                    {'freq': 0.6, 'facts': ["cycles", "frequency"], 'valid': True}, 
                    {'freq': 0.2, 'facts': ["cycles", "cpi"], 'valid': False}, 
                    {'freq': 0.2, 'facts': ["cycles", "ipc"], 'valid': False}, 
                    {'freq': 0.2, 'facts': ["cpi", "period"], 'valid': False}, 
                    {'freq': 0.2, 'facts': ["ipc", "frequency"], 'valid': False}, 
                    {'freq': 0.2, 'facts': ["instructions", "cpi"], 'valid': False}, 
                    {'freq': 0.2, 'facts': ["instructions", "ipc"], 'valid': False}, 
                    {'freq': 0.2, 'facts': ["instructions", "period"], 'valid': False}, 
                    {'freq': 0.2, 'facts': ["instructions", "frequency"], 'valid': False}, 
                    {'freq': 0.2, 'facts': ["instructions", "cycles"], 'valid': False}
                ]

    frequencies = ["kHz", "MHz", "GHz"]  # 10^3, 10^6, 10^9
    periods = ["microseconds", "nanoseconds", "picoseconds"]  # 10^-6, 10^-9, 10^-12
    periodValues = [.000001, .000000001, .000000000001]
    freqNumbers = [1, 2, 2.5, 4, 5]
    freqPowers = [1, 10, 100]
    millions = [" million", " billion", " trillion"]  # 10^6, 10^9, 10^12
    millionValues = [1000000, 1000000000, 1000000000000]

    freqNumber = random.choice(freqNumbers) * random.choice(freqPowers)
    periodNumber = 1000.0 / freqNumber
    fIndex = random.randint(0, len(frequencies) - 1)
    frequency = f'{freqNumber} {frequencies[fIndex]}'
    period = f'{periodNumber:.2f} {periods[fIndex]}'
    periodValue = periodNumber * periodValues[fIndex]

    cpi = 0
    while cpi == 0:
        cpi = round(random.random() * (2 - 0.5) * 0.5, 1)
    ipc = 1.0 / cpi

    instructionsNumber = random.randint(1, 1001)
    iIndex = random.randint(0, len(millions) - 1)
    instructions = f'{instructionsNumber} {millions[iIndex]}'
    cycles = instructionsNumber * cpi
    
    cycles = f'{str(int(cycles)) if cycles > 100 else str(round(cycles, 3))} {millions[iIndex]}'
    cyclesValue = round(instructionsNumber * cpi, 3) * millionValues[iIndex]
    timeInSeconds = cyclesValue * periodValue

    qdata = {
        'ipc': round(ipc, 3),
        'cpi': round(cpi, 3),
        'frequency': frequency,
        'instructions': instructions,
        'cycles': cycles,
        'period': period
    }

    template = random.choices(templates, weights=[x['freq'] for x in templates])[0]
    
    formattedFacts = [f'<li>{facts[k].format(qdata[k])}</li>' for k in template['facts']]
    random.shuffle(formattedFacts)

    data['params']['facts'] = ''.join(formattedFacts)
    data['correct_answers']['execTime_actual'] = timeInSeconds if template['valid'] else 'cannot be determined'

    if not template['valid']:
        data['correct_answers']['execTime_display'] = 'cannot be determined'
    
    # round(x,3) = 0 if x < 0.001, so change to scientific notation for very small numbers
    # this case is supposed to be very rare, but several students have already encountered this issue
    elif round(timeInSeconds, 3) == 0:
        # reference for formatting the number: https://www.kite.com/python/answers/how-to-print-a-number-in-scientific-notation-in-python
        data['correct_answers']['execTime_display'] = '{:.3e}'.format(timeInSeconds)

    else:
        data['correct_answers']['execTime_display'] = round(timeInSeconds, 3)

    return data

def parse(data):

    subA = data['submitted_answers']['execTime_display']

    NoneType = type(None)
    if isinstance(subA, NoneType):
        data['format_errors']['execTime_display'] = "Cannot be left blank"
        return

    try:
        float(subA)

    except ValueError:
        if subA.lower() != 'na':
            data['format_errors']['execTime_display'] = "Answer must be a number or NA"
        return

    except TypeError:
        if subA.lower() != 'na':
            data['format_errors']['execTime_display'] = "Answer must be a number or NA"
        return

    return data

def grade(data):
    true_value = data['correct_answers']['execTime_actual']
    sub_value = data['submitted_answers']['execTime_display']

    if true_value == 'cannot be determined':
        if sub_value == 'NA':
            data['score'] = 1
            data['partial_scores']['execTime_display'] = {'score': 1}
            return
        else:
            data['score'] = 0
            data['partial_scores']['execTime_display'] = {'score': 0}
            return            

    try:
        abs_error = abs(true_value - float(sub_value))
        rel_error = abs_error / true_value

    except ValueError:
        data['score'] = 0
        data['partial_scores']['execTime_display'] = {'score': 0}
        return

    except TypeError:
        data['score'] = 0
        data['partial_scores']['execTime_display'] = {'score': 0}
        return


    if rel_error < 2e-2 or abs_error < 1e-8:
        data['score'] = 1
        data['partial_scores']['execTime_display'] = {'score': 1}
        return

    else:
        data['score'] = 0
        data['partial_scores']['execTime_display'] = {'score': 0}
        return


    