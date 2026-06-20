from digital_logic.digitalLogic import *
from digital_logic.constants import youtube_videos

def generate(data):
    expression = gen_expression(2, 1)
    data['correct_answers']['expression'] = expression

    data['params']['video_hash'] = youtube_videos['t2e']

    table = get_truth_table(expression, 2)
    data['correct_answers']['tt'] = f'[{", ".join(str(table[f"{i:02b}"]) for i in range(4))}]'

def grade(data):
    try:
        student_answer = get_truth_table(data['submitted_answers']['expression'],2)
    except:
        data['score'] = 0
        data['feedback']['msg'] = 'Your submitted answer contained unacceptable characters'

        return data
    
    correct_answer = get_truth_table(data['correct_answers']['expression'],2)

    data['score'] = 1 if student_answer == correct_answer else 0
    # override the score badge on the pl-string-input
    data['partial_scores']['expression']['score'] = data['score']
    data['feedback']['msg'] = ''

    return data