import random
from itertools import product
import re 

LOGIC_EXPRS = [
	("OR", lambda x, y: x | y),
	("AND", lambda x, y: x & y),
	("XOR", lambda x, y: x ^ y),
	("NOR", lambda x, y: not (x | y)),
	("NAND", lambda x, y: not (x & y)),
	("NOT", lambda x, y: not x),
]

LOGIC_EXPRS_DEBUG = [
	'    or    or1(A_or_B, {}, {});',
	'    and   and1(A_and_B, {}, {});',
    '    xor   xor1(A_xor_B, {}, {});',
    '    nor   nor1(A_nor_B, {}, {});',
    '    nand  nand1(A_nand_B, {}, {});',
    '    not   not1(not_A, {}, {});',
]

# extracts the output from the logic expressions
def extract_logic_exprs_output(s):
    match = re.search(r'\((.*?)\,', s)
    if match:
        return match.group(1)


# removes given characters based on num_to_remove range
def remove_chars(s, chars_to_remove, num_to_remove=(0, 0)):
    s_list = list(s)
    for char in chars_to_remove:
        num = random.randint(*num_to_remove)
        for i in range(num):
            if char in s_list:
                index = random.choice([i for i, c in enumerate(s_list) if c == char])
                s_list[index] = ''
    return ''.join(s_list)



MUX2V = '''// Correct implementation of mux2v, do not edit
module mux2v(out, A, B, control);   // a 2-input multiplexer
   output      out;
   input       A, B;
   input       control;
   wire        wA, wB, not_control;
        
   not   n1(not_control, control);
   and   a1(wA, A, not_control);
   and   a2(wB, B, control);
   or    o1(out, wA, wB);

endmodule // mux2

'''

HEADER = '// Debug this module\nmodule logicunit(out, A, B, control);'

DECLARATIONS = [
	'    output      out;\n',
    '    input       A, B;\n',
    '    input [1:0] control;\n',
]

def generate(data):
	# Generate a random 2-input truth table with 4 rows that correspond to 
	# different logic expressions
	random_arr = list(range(len(LOGIC_EXPRS)))
	random.shuffle(random_arr)
	
	output = [] # will use this to construct the output that will be compared with the verilog output

	# Generate possible combos for inputs for each control signal 
	AB_inputs = list(product([0, 1], repeat = 2))

	comment = '// Logic Unit Specification \n'

	# 4 control signals, 4 cases for each signal, so 16 cases
	for i, x in enumerate(random_arr[:4]):
		logic_str = LOGIC_EXPRS[x][0]
		logic_op = LOGIC_EXPRS[x][1]
		ctrl_bin = '{0:02b}'.format(i)
		op_string = f"A {logic_str} B" if logic_str != "NOT" else "NOT A"
		if logic_str != "NOT":
			comment += f"// control = {ctrl_bin}: A {logic_str} B\n"
		else:
			comment += f"// control = {ctrl_bin}: NOT A\n"


		create_output_str = lambda A, B: f"A={A} B={B} Control={ctrl_bin} Out={int(logic_op(A, B))}"
		output.extend([create_output_str(A, B) for (A, B) in AB_inputs])

		# send operation to HTML
		data["params"][f"op{i}"] = op_string

	# desired output sequence must go in data["correct_answers"]["output"]
	# should look something like
	# A=0 B=0 Control=00 Out=0 
	# A=0 B=1 Control=00 Out=1 
	data["correct_answers"]["output"] = output

	# num_chars_input is the number of characters in the "inputs = xxxx" string, including the two spaces after
	data["correct_answers"]["num_chars_input"] = 19
	data["correct_answers"]["filename"] = "lu"




	# choose len-1 random declarations from DECLARATIONS
	chosen_declarations = ''.join(random.sample(DECLARATIONS, len(DECLARATIONS)-1)) 

	# different selection input orderings for the logic expressions
	orderings = [("A", "B"), ("A", "A"), ("B", "B")]

	# the 4 chosen logic expressions from LOGIC_EXPRS_DEBUG
	chosen_logic_exprs = [LOGIC_EXPRS_DEBUG[idx].format(*(orderings[0])) for idx in random_arr[:4]]
        
	# swaps the selection inputs for one of the logic expressions
	idx = random.randint(0, 3)
	orderings_idx = random.randint(1, 2)
	chosen_logic_exprs[idx] = LOGIC_EXPRS_DEBUG[random_arr[idx]].format(*(orderings[orderings_idx]))

	# extract the output from the logic expressions
	extracted_logic_output = [extract_logic_exprs_output(LOGIC_EXPRS_DEBUG[i]) for i in random_arr[:4]]
	
	# use mux2v to create the logic unit
	# input for mux2v is the output from the logic expressions
	mux_1 = f"	\n	mux2v (out_1, {extracted_logic_output[1]}, {extracted_logic_output[0]}, control[0]);\n"
	mux_2 = f"	mux2v (out_2, {extracted_logic_output[2]}, {extracted_logic_output[3]}, control[0]);"
	mux_3 = f"	\n	mux2v (out, out_1, out_2, control[1]);\n"

	# add all the parts together to create the logic unit
	logic_unit = HEADER + '\n' + chosen_declarations + '\n' + '\n'.join(chosen_logic_exprs) + '\n' + mux_1 + mux_2 + mux_3 + '\nendmodule // logicunit\n'
	
	# remove given characters from the logic unit
	logic_unit = remove_chars(logic_unit, ")", (1, 1))
	logic_unit = remove_chars(logic_unit, ";", (1, 2))
	logic_unit = remove_chars(logic_unit, ",", (1, 1))

	data["params"]["_workspace_files"] = [
		{
			"name" : "lu.v", "contents" : comment + logic_unit + '\n\n\n' + MUX2V 
		}
	]


	return data


