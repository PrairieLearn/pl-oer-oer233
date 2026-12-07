def generate(data):
    data["correct_answers"]["q"] = {
    "nodes": {
        "0": {"label": "0", "innerLabel": "00", "transitions": [{"to": "1", "label": "ab+a'b'"}, {"to": "2", "label": "a'b+ab'"}]},
        "1": {"label": "1", "innerLabel": "00", "transitions": [{"to": "2", "label": "a'b+ab'"}, {"to": "3", "label": "ab+a'b'"}]},
        "2": {"label": "2", "innerLabel": "00", "transitions": [{"to": "2", "label": "a'b+ab'"}, {"to": "5", "label": "ab+a'b'"}]},
        "3": {"label": "3", "innerLabel": "00", "transitions": [{"to": "4", "label": "a'b+ab'"}, {"to": "3", "label": "ab+a'b'"}]},
        "4": {"label": "4", "innerLabel": "10", "transitions": [{"to": "4", "label": "1"}]},
        "5": {"label": "5", "innerLabel": "00", "transitions": [{"to": "2", "label": "a'b+ab'"}, {"to": "6", "label": "ab+a'b'"}]},
        "6": {"label": "6", "innerLabel": "01", "transitions": [{"to": "6", "label": "1"}]}
    },
    "start": "0"
}
