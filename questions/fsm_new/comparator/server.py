def generate(data):
    data["correct_answers"]["q"] = {
    "nodes": {
        "0": {"label": "0", "innerLabel": "00", "transitions": [{"to": "0", "label": "a'b'+ab+r"}, {"to": "1", "label": "a'br'"}, {"to": "2", "label": "ab'r'"}]},
        "1": {"label": "1", "innerLabel": "01", "transitions": [{"to": "0", "label": "r"}, {"to": "1", "label": "a'b'r'+abr'+a'br'"}, {"to": "2", "label": "ab'r'"}]},
        "2": {"label": "2", "innerLabel": "10", "transitions": [{"to": "0", "label": "r"}, {"to": "2", "label": "a'b'r'+abr'+ab'r'"}, {"to": "1", "label": "a'br'"}]}
    },
    "start": "0"
}
