import random

def generate(data):

    questions = [
    {"prompt": "GETS for A", "correct": "DOWN&SRC", "explanation": "Processor 1 has the up to date version of the block and so sources the data to Processor 2.  Since Processor 2 needs an read-only copy, Processor 1 downgrades its copy to shared."},
    {"prompt": "GETX for A", "correct": "INV&SRC", "explanation": "Processor 1 has the up to date version of the block and so sources the data to Processor 2.  Since Processor 2 needs an exclusive copy, Processor 1 invalidates its copy."},
    {"prompt": "GETS for B", "correct": "NONE", "explanation": "Since Processor 2 only wants a read-only copy, Processor 1 can keep its read-only copy."},
    {"prompt": "GETX for B", "correct": "INV", "explanation": "Since Processor 2 only wants an exclusive copy of the block, Processor 1 has to invalidate its copy."}
    ]

    question = random.choice(questions)
    choice_dict = {"DOWN&SRC": "false", "INV&SRC": "false", "INV": "false", "NONE": "false"}
    choice = question["correct"]
    choice_dict[choice] = "true"

    data['params']['prompt'] = question['prompt']
    data['params']['explanation'] = question.get('explanation')

    html_element = f'''<pl-multiple-choice answers-name="mcq" weight="1" order="fixed">
        <pl-answer correct="{choice_dict["INV"]}">Invalidates its copy of the cache block</pl-answer>
        <pl-answer correct="{choice_dict["INV&SRC"]}">Invalidates its copy of the cache block and sends ("sources") the data to Processor 2</pl-answer>
        <pl-answer correct="false">Sets it copy of the cache block to shared state</pl-answer>
        <pl-answer correct="{choice_dict["DOWN&SRC"]}">Sets it copy of the cache block to shared state, sends the data to Processor 2, and writes back</pl-answer>
        <pl-answer correct="{choice_dict["NONE"]}">Does nothing</pl-answer>
        </pl-multiple-choice>'''

    data['params']['element'] = html_element
