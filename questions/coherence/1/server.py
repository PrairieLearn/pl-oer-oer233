import random

def generate(data):

    questions = [
    {"prompt": "Processor 1 loads A", 
     "correct": "NONE", 
     "explanation": "Processor 1 already has A in the Modified state, which grants read and write permission."},
    {"prompt": "Processor 1 loads B",
     "correct": "NONE", 
     "explanation": "Processor 1 already has B in the Shared state, which grants read permission."},
    {"prompt": "Processor 1 loads C", 
     "correct": "GETS",
     "explanation": "Processor 1 doesn't have block C so needs to request a Shared copy to get read permission."},
    {"prompt": "Processor 2 loads C", 
     "correct": "NONE", 
     "explanation": "Processor 2 already has C in the Shared state, which grants read and write permission."},
    {"prompt": "Processor 2 loads B", 
     "correct":"GETS", 
     "explanation": "Processor 2 doesn't have block B so needs to request a Shared copy to get read permission."}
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
