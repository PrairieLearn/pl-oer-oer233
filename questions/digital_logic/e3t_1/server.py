from digital_logic.digitalLogic import *
from digital_logic.constants import youtube_videos

def generate(data):
    expression = gen_expression(3, 1)

    data['params']['expression'] = expression
    data['params']['video_hash'] = youtube_videos['e2t']

    table = get_truth_table(expression, 3)
    
    data['correct_answers']['out'] = f'[{", ".join(str(table[f"{i:03b}"]) for i in range(8))}]'