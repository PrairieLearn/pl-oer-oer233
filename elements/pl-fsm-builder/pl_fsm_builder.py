import html
import json
from collections.abc import Callable
from collections import Counter

import chevron
import json_utils as ju
import lxml.html
import prairielearn as pl
from itertools import product
import csv
from io import StringIO
import re
import sympy
import random
from boolean_parser import eval_ast
from boolean_parser import create_ast

INPUTS_DEFAULT = "i"
OUTPUTS_DEFAULT = "o"
WEIGHT_DEFAULT = 1
ALLOWED_INPUT_COMB = None
START_DEFAULT = "0"
SIM_LENGTH_DEFAULT = 10
NUM_SIMULATIONS_DEFAULT = 10
HEIGHT_DEFAULT = 600

FSM_BUILDER_MUSTACHE_TEMPLATE_NAME = "pl-fsm-builder.mustache"


def prepare(element_html: str, data: pl.QuestionData) -> None:
    element = lxml.html.fragment_fromstring(element_html)
    required_attribs = ["answers-name"]
    optional_attribs = [
        "weight",
        "height",
        "inputs",
        "outputs",
        "start",
        "allowed-input-comb",
        "sim-length",
        "num-simulations"
    ]
    pl.check_attribs(element, required_attribs, optional_attribs)

    name = pl.get_string_attrib(element, "answers-name")

    inputs_list = list(pl.get_string_attrib(element, "inputs", INPUTS_DEFAULT))

    allowed_input_comb = pl.get_string_attrib(element, "allowed-input-comb", ALLOWED_INPUT_COMB)
    if allowed_input_comb != None:
        allowed_input_comb = string_to_list(allowed_input_comb)
        len_input_comb = len(allowed_input_comb)
        if len_input_comb == 0:
            raise ValueError(
                f"allowed-input-comb must be at least 1, not {len_input_comb}."
            )
        elif len_input_comb > 2**len(inputs_list):
            raise ValueError(
                f"number of allowed-input-comb must not be greater than 2^{len(inputs_list)}."
            )
        for val in range(len_input_comb):
            number = int(allowed_input_comb[val])
            if number >= 2**len(inputs_list):
                raise ValueError(
                    f"value of any allowed-input-comb must not be greater than 2^{len(inputs_list)}."
                )
            allowed_input_comb[val] = number
    else:
        allowed_input_comb = []
        for val in range(2**len(inputs_list)):
            allowed_input_comb.append(val)

    if any(inputs_element.isspace() for inputs_element in inputs_list):
        raise ValueError("Inputs string should not contain whitespace.")

    ops_list = ['(',')','+','*',"'",'1']

    # Parse inputs string into set
    inputs = ju.list_as_set(inputs_list)

    outputs_list = list(pl.get_string_attrib(element, "outputs", OUTPUTS_DEFAULT))

    if any(outputs_element.isspace() for outputs_element in outputs_list):
        raise ValueError("Outputs string should not contain whitespace.")

    # Initialize dictionary
    data["params"][name] = {}

    # make sure that everything is in 
    ans_fsm = data['correct_answers'][name]
    for key in ans_fsm:
        for ii in range(len(ans_fsm[key]['transitions'])):
            if isinstance(ans_fsm[key]['transitions'][ii]['exp'], int):
                ans_fsm[key]['transitions'][ii]['exp'] = str(ans_fsm[key]['transitions'][ii]['exp'])
            if isinstance(ans_fsm[key]['transitions'][ii]['next'], int):
                ans_fsm[key]['transitions'][ii]['next'] = str(ans_fsm[key]['transitions'][ii]['next'])
        for out_key in ans_fsm[key]['outputs']:
            if isinstance(ans_fsm[key]['outputs'][out_key], int):
                ans_fsm[key]['outputs'][out_key] = str(ans_fsm[key]['outputs'][out_key])

    data['correct_answers'][name]

    # Save parameters to data dict
    data["params"][name]["ops_list"] = ops_list
    data["params"][name]["inputs_list"] = inputs_list
    data["params"][name]["allowed_input_comb"] = allowed_input_comb
    data["params"][name]["outputs_list"] = outputs_list

def render(element_html: str, data: pl.QuestionData) -> str:
    element = lxml.html.fragment_fromstring(element_html)
    name = pl.get_string_attrib(element, "answers-name")
    inputs_list = data["params"][name]["inputs_list"]
    allowed_input_comb = data["params"][name]["allowed_input_comb"]
    ops_list = data["params"][name]["ops_list"]
    display_input_comb = decimal_to_boolean_functions(allowed_input_comb, inputs_list)
    outputs_list = data["params"][name]["outputs_list"]

    editable = data["editable"]
    display_dict_name = f"{name}-raw"
    display_json = data["raw_submitted_answers"].get(display_dict_name, None)
    feedback = None
    if name in data['partial_scores']:
        feedback = data['partial_scores'][name].get('feedback',None)

    if data["panel"] == "question":
        html_params = {
            "question": True,
            "answers_name": name,
            "display_json": json.dumps(display_json),
            "inputs_list": json.dumps(inputs_list + ops_list),
            "num_outputs": len(outputs_list),
            "inputs_chars": ", ".join(inputs_list),
            "display_input_comb": ", ".join(display_input_comb),
            "outputs_chars": "".join(outputs_list),            
            "format_errors_json": json.dumps(data["format_errors"].get(name, None)),
            "editable": editable,
            "height": pl.get_integer_attrib(element, "height", HEIGHT_DEFAULT),
            "max_states": data["params"][name].get("max_states", 0),
        }

        with open(FSM_BUILDER_MUSTACHE_TEMPLATE_NAME) as f:
            return chevron.render(f, html_params).strip()
    elif data["panel"] == "submission":
        html_params = {
            "submission": True,
            "answers_name": name,
            "display_json": json.dumps(display_json),
            "inputs_list": json.dumps(inputs_list),
            "num_outputs": len(outputs_list),
            "inputs_chars": ", ".join(inputs_list),
            "outputs_chars": "".join(outputs_list),            
            "format_errors_json": json.dumps(data["format_errors"].get(name, None)),
            "editable": False,
            "feedback": feedback,
        }

        if name in data["format_errors"]:
            html_params["parse_errors"] = data["format_errors"][name]
        
        with open(FSM_BUILDER_MUSTACHE_TEMPLATE_NAME) as f:
            return chevron.render(f, html_params).strip()
        
def parse(element_html: str, data: pl.QuestionData) -> None:
    element = lxml.html.fragment_fromstring(element_html)
    name = pl.get_string_attrib(element, "answers-name")

    sub_format_errors = []

    try:
        fsm_json = json.loads(data["raw_submitted_answers"][f"{name}-raw"])
    except json.JSONDecodeError:
        sub_format_errors.append("Could not parse submission.")
        return

    inputs_list = data["params"][name]["inputs_list"]
    allowed_input_comb = data["params"][name]["allowed_input_comb"]
    outputs_list = data["params"][name]["outputs_list"]

    #################################
    ### Construct simulatable FSM ###
    #################################
    # sub_fsm is simulatable FSM with format that matches correct-answer

    ###################
    ### Parse Nodes ###
    ###################
    # Convert nodes to simulatable format (see correct_answers format)
    # Make sure labels are unique and all states have valid outputs

    startNode = None
    sub_fsm = {}
    labels = []
    for ii in range(len(fsm_json['nodes'])):
        outputs = {}
        label = fsm_json['nodes'][ii]['label']
        labels.append(label)
        output_val = fsm_json['nodes'][ii]['text']
        if output_val == '':
            sub_format_errors.append(f'Output value in state <code>{label}</code> left blank')
        for jj in range(len(outputs_list)):
            output = outputs_list[jj]
            if output_val != '' and output_val[jj:jj+1] == '':
                sub_format_errors.append(f'Output value in state <code>{label}</code> has insufficient bits')
                break
            outputs.update({output: output_val[jj:jj+1]})
        sub_fsm.update({str(ii): {"transitions": [], "outputs": outputs, "label": label}})

    if any(count > 1 for count in Counter(labels).values()):
        sub_format_errors.append(f'More than one state has the same name')

    ###################
    ### Parse Links ###
    ###################
    # Convert Links to simulatable transitions
    # Makes sure there is at least one start state
    # Makes sure all transitions have a Boolean expression
    for ii in range(len(fsm_json['links'])):
        if fsm_json['links'][ii]['type'] == 'Link':
            start = str(fsm_json['links'][ii]['nodeA'])
            end = str(fsm_json['links'][ii]['nodeB'])
            expression = fsm_json['links'][ii]['text']
        elif fsm_json['links'][ii]['type'] == 'SelfLink':
            start = str(fsm_json['links'][ii]['node'])
            end = start
            expression = fsm_json['links'][ii]['text']
        elif fsm_json['links'][ii]['type'] == 'StartLink' and startNode == None:
            startNode = str(fsm_json['links'][ii]['node'])
            continue
        else: # startNode != None
            sub_format_errors.append(f'More than one start state indicated')

        if expression == '':
            sub_format_errors.append(f'Boolean expression for state transition leaving {start} state was left blank')

        sub_fsm[start]['transitions'].append({'exp': expression, "next": end})

    ######################
    ### Validate Links ###
    ######################
    # Validate that all possible transitions are present and there are no duplicates

    # Use comb_list to check for that all input combinations are assigned and assigned at least once
    for ii in range(len(sub_fsm)):

        # Create a dictionary for each False, True combination and initialize each entry to False
        # Each entry has format [{'var1': False/True, 'var2': False/True,...'eval': False}]
        num_vars = len(inputs_list)
        combinations = list(product([False, True], repeat=num_vars)) # create a list of all False, True combinations
        state_eval = [dict(zip(inputs_list, comb)) for comb in combinations]
        for comb in state_eval:
            comb.update({'eval': False}) # flag whether any transition has been true for combination

        # Get transitions for current state
        transitions = sub_fsm[str(ii)]['transitions']
        expressions = []
        for jj in range(len(transitions)):
            exp = transitions[jj]['exp']
            try:
                sub_exp = create_ast(transitions[jj]['exp'])
            except:
                exp = exp.replace("'","&#39;") # escape ' to avoid html render issues
                sub_format_errors.append(f"Your Boolean expression <code>{exp}</code> is malformed")
                continue
            trans_eval = parse_boolean_expression(inputs_list, sub_exp)

            for kk in allowed_input_comb:
                if trans_eval[kk]['eval']:
                    if state_eval[kk]['eval']:
                        duplicate_transition = get_boolean_expression(inputs_list, state_eval[kk])
                        sub_format_errors.append(f"Multiple state transitions defined for {duplicate_transition} from state <code>{fsm_json['nodes'][ii]['label']}</code>")
                    else:
                        state_eval[kk]['eval'] = True

        for jj in allowed_input_comb:
            if state_eval[jj]['eval'] == False:
                missing_transition = get_boolean_expression(inputs_list, state_eval[jj])
                sub_format_errors.append(f"Missing transition for {missing_transition} from state <code>{fsm_json['nodes'][ii]['label']}</code>")

    #############################
    ### Check for start state ###
    #############################
    if startNode == None:
        sub_format_errors.append(f"Start state is not specified")
    else:
        sub_fsm.update({'start': startNode})

    ####################################
    ### Save simulatable student FSM ###
    ####################################
    data["submitted_answers"][name] = sub_fsm
    if len(sub_format_errors) != 0:
        data['format_errors'][name] = {'message': sub_format_errors}

def grade(element_html: str, data: pl.QuestionData) -> None:

    element = lxml.html.fragment_fromstring(element_html)
    name = pl.get_string_attrib(element, "answers-name")
    weight = pl.get_integer_attrib(
        element, "weight", WEIGHT_DEFAULT
    )
    sim_length = pl.get_integer_attrib(
        element, "sim-length", SIM_LENGTH_DEFAULT
    )
    num_simulations = pl.get_integer_attrib(
        element, "num-simulations", NUM_SIMULATIONS_DEFAULT
    )

    inputs_list = data["params"][name]["inputs_list"]
    allowed_input_comb = data["params"][name]["allowed_input_comb"]
    outputs_list = data["params"][name]["outputs_list"]

    sub_fsm = data["submitted_answers"][name]
    ans_fsm = data["correct_answers"][name]

    ans_start = pl.get_string_attrib(element, "start", START_DEFAULT)

    feedback = ''
    num_correct = 0

    # Run 10 simulations 
    for case in range(num_simulations):
        if data['params'].get('in_seq') is None:
            # Generate input bit sequence for simulation
            # Input sequence is 10 inputs long
            input_sequence = []
            for ii in range(sim_length):
                input_comb = {}
                input_choice = random.choice(allowed_input_comb)
                in_bin = f"{input_choice:0{len(inputs_list)}b}"
                for jj in range(len(inputs_list)):
                    input_comb.update({inputs_list[jj]: int(in_bin[jj])})
                input_sequence.append(input_comb)
        else:
            input_sequence = data['params']['in_seq'][case]

        #######################
        ### Run simulations ###
        #######################
        sub_start = sub_fsm['start']

        sub_sequence = fsm_simulator(sub_fsm, input_sequence, sub_start)
        ans_sequence = fsm_simulator(ans_fsm, input_sequence, ans_start)

        ########################
        ### Grade simulation ###
        ########################

        if sub_sequence == ans_sequence:
            num_correct += 1
        else:
            feedback = "<p>An example failing test case:<br>"
            for in_bit in range(len(inputs_list)):
                bit = inputs_list[in_bit]
                feedback += f"<pl-code>{bit}: "
                for ii in range(len(input_sequence)):
                    feedback += str(input_sequence[ii][bit])
                feedback += f"</pl-code></p>"
            feedback += "<p>Desired output:<br>"
            for out_bit in range(len(outputs_list)):
                bit = outputs_list[out_bit]
                feedback += f"<pl-code>{bit}: "
                for ii in range(len(ans_sequence)):
                    feedback += str(ans_sequence[ii][bit])
                feedback += f"</pl-code></p>"
            feedback += "<p>Your output:<br>"
            for out_bit in range(len(outputs_list)):
                bit = outputs_list[out_bit]
                feedback += f"<pl-code>{bit}: "
                for ii in range(len(sub_sequence)):
                    feedback += str(sub_sequence[ii][bit])
                feedback += f"</pl-code></p>"


    feedback = f'<p>Your FSM passed {num_correct} out of {num_simulations} test cases</p>' + feedback
    score = num_correct / num_simulations
    data['partial_scores'][name] = {"score": score, "weight": weight, "feedback": feedback}

def parse_boolean_expression(inputs_list, sub_exp):
    '''
    inputs_list is list of input variables
    sub_exp is the string of the Boolean expression to evaluate
    comb_list returns a list of dictionary entries evaluating the Boolean function
    '''
    num_vars = len(inputs_list)
    combinations = list(product([False, True], repeat=num_vars))
    comb_list = [dict(zip(inputs_list, comb)) for comb in combinations]
    for comb in comb_list:
        comb.update({"eval": eval_ast(sub_exp, comb)})

    return comb_list

def get_boolean_expression(inputs_list, comb_dict):  
    expression = ''
    for var in inputs_list:
        expression += var
        if comb_dict[var]:
            expression += " = 1 "
        else:
            expression += " = 0 "
    return expression

def fsm_simulator(fsm, input_sequence, start_state):
    '''
    fsm is a array of dictionary entries that specifies states and their transitions
    input_sequence is a list of 0s and 1s that indicates what input sequence should be simulated
    start_state indicates what state should be used to start the simulation
    output_sequence is a list of 0s and 1s that indicates the values produced by the FSM
    '''
    output_sequence = []
    current = start_state
    for ii in range(len(input_sequence)):
        output = fsm[current]['outputs']
        input_data = input_sequence[ii]
        current = get_next_state(fsm, input_data, current)
        output_sequence.append(output)

    output = fsm[current]['outputs']
    output_sequence.append(output)
    return output_sequence

def get_next_state(fsm, input_orig, current):
    '''
    Determines the next state of the fsm based on current state and the input data
    ''' 
    input_data = input_orig.copy() # copy original input value to not corrupt original
    for key in input_data:
        if input_data[key] == 1:
            input_data[key] = True
        else:
            input_data[key] = False

    for jj in range(len(fsm[current]['transitions'])):
        exp = create_ast(fsm[current]['transitions'][jj]['exp'])
        if eval_ast(exp, input_data):
            return fsm[current]['transitions'][jj]['next']

def decimal_to_boolean_functions(decimal_list, variables):

    n_vars = len(variables)
    max_value = 2 ** n_vars

    if any(d >= max_value for d in decimal_list):
        raise ValueError(f"Decimal values must be less than {max_value} for {n_vars} variables.")

    result = []
    for number in decimal_list:
        binary = f"{number:0{n_vars}b}"  # Convert to binary with leading zeros
        terms = []
        for bit, var in zip(binary, variables):
            if bit == '0':
                terms.append(f"{var}'")
            else:
                terms.append(var)
        result.append(''.join(terms))
    return result

def string_to_list(raw_string: str | None) -> list[str]:
    """Convert a comma-separated list of column names into an array"""
    if not raw_string:
        return raw_string

    raw_string = "".join(raw_string.splitlines()).strip()
    if raw_string.startswith("[") and raw_string.endswith("]"):
        raw_string = raw_string[1:-1].strip()

    reader = csv.reader(
        StringIO(raw_string),
        delimiter=",",
        escapechar="\\",
        quoting=csv.QUOTE_NONE,
        skipinitialspace=True,
        strict=True,
    )
    return [item.strip() for item in next(reader)]