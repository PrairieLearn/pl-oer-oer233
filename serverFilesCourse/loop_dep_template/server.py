from random import choice
import chevron
import os

#   Generates question html
#   @param dict PL data object
#   @param list list of questions. Each question in the form [code : str, answer: str, feedback: str]
def generate(data, questions : list):

    code, answer, feedback = choice(questions)

    render_obj = {
        'code': code,
        'RAW': False,
        'WAR': False,
        'WAW': False,
        'NODEP': False,
        'feedback': feedback
    }

    render_obj[answer] = True

    with open(os.path.join(data["options"]["server_files_course_path"], "loop_dep_template", "question.html")) as f:
        data["params"]["question"] = chevron.render(f, render_obj)

