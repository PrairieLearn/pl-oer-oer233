import os.path
from random import choice
import chevron

# Generates a multiple choice template given a prompt list
# Prompts are in the form:
# {
#   'prompt': str,
#   'trueAnswers': list(str),
#   'falseAnswers': list(str)
# }
# This is consistent with the v2 template, although some variables needed for v2 go unused here.
def generate(data, prompts, number_answers=None):
    
    question_data = choice(prompts)

    SELF_DIR = os.path.join(data["options"]["server_files_course_path"], "multiple_choice_template")

    true_answers = question_data["trueAnswers"]
    false_answers = question_data["falseAnswers"]

    # We store the rendered chevron templates here so we can add them to the final file
    rendered_questions = []
    with open(os.path.join(SELF_DIR, "choice.html"), 'r') as c:
        # Chevron can't render the same file twice without a seek, so we just save it here
        choice_template = c.read()
        # Rendering all questions in the same capacity, just changing the correct parameter.
        # It's fine if we render all of the questions in the prompt, because PL later decides on which to show
        for ans in true_answers:
            render_obj = {
                'correct': True,
                'statement': ans
            }
            rendered_questions.append(chevron.render(choice_template, render_obj))

        for ans in false_answers:
            render_obj = {
                'correct': False,
                'statement': ans
            }
            rendered_questions.append(chevron.render(choice_template, render_obj))

    render_obj = {
        'prompt': question_data["prompt"],
        'choices': "".join(rendered_questions),
        'number-answers': "number_answers={}".format(number_answers) if number_answers != None else "",
    }

    with open(os.path.join(SELF_DIR, "question.html")) as q:
        data["params"]["question"] = chevron.render(q, render_obj)