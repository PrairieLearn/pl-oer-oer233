import json
from random import choice

# Picks a question from questions.json and formats the answer
def generate(data):
    questions_f = open(data["options"]["question_path"] + '/questions.json')
    questions_json = json.load(questions_f)

    question_info = choice(questions_json['questions'])

    data["params"]["statement"] = question_info[0]

    # If statement is correct, set 'True' to correct answer.
    if question_info[1] == True:
        data["params"]["answer_t"] = "true"
        data["params"]["answer_f"] = "false"
    else:
        data["params"]["answer_t"] = "false"
        data["params"]["answer_f"] = "true"
    
    data["params"]["feedback_answer"] = str(question_info[1])
    data["params"]["feedback"] = question_info[2]