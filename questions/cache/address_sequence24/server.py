#   In /serverFilesCourse to use the common path.
#   see https://prairielearn.readthedocs.io/en/latest/faq/#how-can-i-make-a-block-that-can-be-re-used-in-many-questions
import address_sequence_template.server as template

#################
#   The template files are in the same style as a question, so this is akin to copy-pasting the code.
#   Template argument 'level' for this question is set as data['_level'] in generate().
#   This is a verbose way to say 'from address_sequence_template.server import generate, parse' but a file with only imports was too obscure.
#################

#   The imported generate function returns the rendered html itself in data['params']['question'].
#   This is to avoid having to copy question.html into every question that uses the template.
def generate(data):
    data["params"]["_level"] = 24
    template.generate(data)

#   The question template adds only these two functions, but each new function would require a similar declaration.
def parse(data):
    template.parse(data)

