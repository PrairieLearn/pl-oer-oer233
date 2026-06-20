import random

def generate(data):

    questions = [
    {"prompt": "Processor 1 stores A", "correct": "NONE", "explanation": "Processor 1 already has A in the Modified state, which grants read and write permission."},
    {"prompt": "Processor 1 stores B", "correct": "UPGRADE", "explanation": "Processor 1 has B in the Shared state, which grants read permission, but needs write permission."},
    {"prompt": "Processor 1 stores C", "correct": "GETX", "explanation": "Processor 1 doesn't have block C so needs to request an Exclusive copy (Modified State) to get write permission."},
    {"prompt": "Processor 2 stores C", "correct": "UPGRADE", "explanation": "Processor 2 has C in the Shared state, which grants read permission, but needs write permission."},
    {"prompt": "Processor 2 stores B", "correct": "GETX", "explanation": "Processor 2 doesn't have block B so needs to request an Exclusive copy (Modified State) to get write permission."}
    ]

    question = random.choice(questions)
    choice_dict = {"GETS": "false", "GETX": "false", "UPGRADE": "false", "NONE": "false"}
    choice = question["correct"]
    choice_dict[choice] = "true"

    data['params']['prompt'] = question['prompt']
    data['params']['explanation'] = question.get('explanation')

    html_element = f'''<pl-multiple-choice answers-name="mcq" weight="1" order="fixed">
        <pl-answer correct="{choice_dict["GETS"]}">GETS</pl-answer>
        <pl-answer correct="{choice_dict["GETX"]}">GETX</pl-answer>
        <pl-answer correct="{choice_dict["UPGRADE"]}">UPGRADE</pl-answer>
        <pl-answer correct="{choice_dict["NONE"]}">No coherence action</pl-answer>
        </pl-multiple-choice>'''

    data['params']['element'] = html_element
