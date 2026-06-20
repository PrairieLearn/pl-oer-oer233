import lxml.html
from html import escape
import chevron
import prairielearn as pl

def prepare(element_html, data):
    element = lxml.html.fragment_fromstring(element_html)
    required_attribs = ['answers-name']
    optional_attribs = []
    pl.check_attribs(element, required_attribs, optional_attribs)

def render(element_html, data):
    element = lxml.html.fragment_fromstring(element_html)
    name = pl.get_string_attrib(element, 'answers-name')

    if data['panel'] == 'question':
        html_params = {
            'question': True,
            'name': name,
            'uuid': pl.get_uuid(),
            'format_error': data['format_errors'].get(name, None)
        }

        if name in data['submitted_answers']:
            a_sub = data['submitted_answers'].get(name, None)
            if a_sub is None:
                a_sub = ''
        else:
            a_sub = ''

        html_params['a_sub'] = a_sub

        with open('pl-no-grading-text-area.mustache', 'r', encoding='utf-8') as f:
            html = chevron.render(f, html_params).strip()

    elif data['panel'] == 'submission':
        html_params = {
            'submission': True,
            'uuid': pl.get_uuid(),
            'format_error': data['format_errors'].get(name, None)
        }

        if name in data['submitted_answers']:
            a_sub = data['submitted_answers'].get(name, None)
            if a_sub is None:
                a_sub = ''
        else:
            a_sub = ''

        html_params['a_sub'] = a_sub

        with open('pl-no-grading-text-area.mustache', 'r', encoding='utf-8') as f:
            html = chevron.render(f, html_params).strip()

    return html


def parse(element_html, data):
    element = lxml.html.fragment_fromstring(element_html)
    name = pl.get_string_attrib(element, 'answers-name')

    # Get submitted answer or return parse_error if it does not exist
    a_sub = data['submitted_answers'].get(name, None)
    if a_sub is None:
        a_sub = ''

    if a_sub == '':
        data['format_errors'][name] = "Text box cannot be left blank"

    data['submitted_answers'][name] = pl.to_json(a_sub)
