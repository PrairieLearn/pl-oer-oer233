from digital_logic.digitalLogic import *
from digital_logic.constants import youtube_videos

def file(data):
    if data['filename'] == 'figure.png':
        return gen_circuit(data['params']['expression'], 2)

def generate(data):
    expression = gen_expression(2, 0)

    data['params']['expression'] = expression
    data['params']['video_hash'] = youtube_videos['c2t']

    table = get_truth_table(expression, 2)
    
    data['correct_answers']['out'] = f'[{table["00"]}, {table["01"]}, {table["10"]}, {table["11"]}]'