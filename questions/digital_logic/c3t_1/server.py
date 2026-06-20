from digital_logic.digitalLogic import *
from digital_logic.constants import youtube_videos

def file(data):
    if data['filename'] == 'figure.png':
        return gen_circuit(data['params']['expression'], 3)

def generate(data):
    expression = gen_expression(3, 1)

    data['params']['expression'] = expression
    data['params']['video_hash'] = youtube_videos['c2t']

    table = get_truth_table(expression, 3)
    
    data['correct_answers']['out'] = f'[{table["000"]}, {table["001"]}, {table["010"]}, {table["011"]}, {table["100"]}, {table["101"]}, {table["110"]}, {table["111"]}]'
