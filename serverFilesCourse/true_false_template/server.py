from random import choice
import chevron
import os

#   Generates True/False type question
#   @param dict PL data object
#   @param list list of questions
def generate(data, questions):

    prompt, is_correct, feedback = choice(questions)

    render_obj = {
        'prompt': prompt,
        'is_correct': is_correct == True,
        'is_incorrect': is_correct == False,
        'feedback': feedback
    }

    with open(os.path.join(data["options"]["server_files_course_path"], "true_false_template", "question.html")) as f:
        data["params"]["question"] = chevron.render(f, render_obj)

