import random 

OPTIONS = [
    "priority_encoder",
    "fives",
    "decoder4e",
    "shifter",
    "udiv",
    "comparator",
    "addone",
    "one_two_set",
    "abs4",
    "prime",
    "ones_count",
    "left_rotator",
]

def read_question(data, option):
    with open(f'specs/{option}.txt', 'r') as file:
        data["params"]["question"] = file.read()

def read_truth_table(data, option):
    with open(f'specs/{option}_table.txt', 'r') as table:
        lines = table.readlines()
    
    # The first line contains header tokens (e.g., "in out" or "first second out")
    header = lines[0].strip().split()
    
    # Use the first data row to determine input tokens and bit widths.
    sample_line = lines[1].strip()
    parts = sample_line.split("outputs =")
    input_str = parts[0].split("=")[1].strip()
    input_tokens = input_str.split()
    input_bit_widths = [len(token) for token in input_tokens]
    
    # The first len(input_tokens) header tokens are input names; the remaining are output names.
    input_names = header[:len(input_tokens)]
    output_names = header[len(input_tokens):]
    num_outputs = len(output_names)
    
    # Build correct answer arrays for each output column.
    correct_answers_cols = [[] for _ in range(num_outputs)]
    for line in lines[1:]:
        line = line.strip()
        if not line:
            continue
        parts = line.split("outputs =")
        outputs_str = parts[1].strip()
        outputs_vals = outputs_str.split()
        for i in range(num_outputs):
            correct_answers_cols[i].append(outputs_vals[i])
    
    # Format the correct-answer attribute.
    if num_outputs == 1:
        correct_answer = "[" + ", ".join(correct_answers_cols[0]) + "]"
    else:
        correct_answer = ", ".join("[" + ", ".join(col) + "]" for col in correct_answers_cols)
    
    # Format input-name and output-name attributes as arrays (in string form).
    input_names = "[" + ", ".join(input_names) + "]"
    output_names = "[" + ", ".join(output_names) + "]"
    
    # Use the computed bit widths for inputs.
    if len(set(input_bit_widths)) == 1:
        bit_width = str(input_bit_widths[0])
    else:
        bit_width = "[" + ", ".join(str(width) for width in input_bit_widths) + "]"
    
    table = f'''
<pl-truth-table 
    answers-name="answer"
    input-name="{input_names}"
    output-name="{output_names}"
    bit-width="{bit_width}"
    correct-answer="{correct_answer}"
    constant-size="8"
    placeholder=""
    show-cell-score="false">
</pl-truth-table>
'''
    data["params"]["table"] = table

def generate(data):
    option = OPTIONS[random.randint(0, len(OPTIONS) - 1)]
    read_question(data, option)
    read_truth_table(data, option)
