from digital_logic.digitalLogic import *
from digital_logic.constants import youtube_videos

def file(data):
    if data['filename'] == 'figure.png':
        return gen_circuit(data['params']['expression'], 3)

def generate(data):
    expression = gen_expression(3, 0)

    data['params']['expression'] = expression
    data['params']['video_hash'] = youtube_videos['c2t']

    table = get_truth_table(expression, 3)
    
    # data['correct_answers']['out_0_0'] = f'[{table["000"]}, {table["001"]}, {table["010"]}, {table["011"]},{table["100"]},{table["101"]},{table["110"]},{table["111"]}]'
    data['correct_answers']['out'] = f"[{', '.join(f'{table[b]}' for b in ['000', '001', '010', '011', '100', '101', '110', '111'])}]"