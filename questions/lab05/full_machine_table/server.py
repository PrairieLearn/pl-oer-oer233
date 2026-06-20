import random

def grade(data):
	data['partial_scores']['alu_op_10'] = {'score': 1}
	data['partial_scores']['rd_src_10'] = {'score': 1}
	data['partial_scores']['write_enable_10'] = {'score': 1}
	data['partial_scores']['alu_src2_10'] = {'score': 1}
	data['partial_scores']['control_type_10'] = {'score': 1}
	data['partial_scores']['mem_read_10'] = {'score': 1}
	data['partial_scores']['word_we_10'] = {'score': 1}
	data['partial_scores']['byte_we_10'] = {'score': 1}
	data['partial_scores']['byte_load_10'] = {'score': 1}
	data['partial_scores']['lui_10'] = {'score': 1}
	data['partial_scores']['slt_10'] = {'score': 1}