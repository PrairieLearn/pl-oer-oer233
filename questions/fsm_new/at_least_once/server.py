def generate(data):
    data["correct_answers"]["q"] = {
    "nodes": {
        "0": {"label": "0", "innerLabel": "0", "transitions": [{"to": "1", "label": "a'b'"}, {"to": "2", "label": "a'b"}, {"to": "3", "label": "ab'"}]},
        "1": {"label": "1", "innerLabel": "0", "transitions": [{"to": "1", "label": "a'b'"}, {"to": "4", "label": "a'b"}, {"to": "5", "label": "ab'"}]},
        "2": {"label": "2", "innerLabel": "0", "transitions": [{"to": "4", "label": "a'b'"}, {"to": "2", "label": "a'b"}, {"to": "6", "label": "ab'"}]},
        "3": {"label": "3", "innerLabel": "0", "transitions": [{"to": "5", "label": "a'b'"}, {"to": "6", "label": "a'b"}, {"to": "3", "label": "ab'"}]},
        "4": {"label": "4", "innerLabel": "0", "transitions": [{"to": "4", "label": "a'b'"}, {"to": "4", "label": "a'b"}, {"to": "7", "label": "ab'"}]},
        "5": {"label": "5", "innerLabel": "0", "transitions": [{"to": "5", "label": "a'b'"}, {"to": "7", "label": "a'b"}, {"to": "5", "label": "ab'"}]},
        "6": {"label": "6", "innerLabel": "0", "transitions": [{"to": "7", "label": "a'b'"}, {"to": "6", "label": "a'b"}, {"to": "6", "label": "ab'"}]},
        "7": {"label": "7", "innerLabel": "1", "transitions": [{"to": "7", "label": "a'b'"}, {"to": "7", "label": "a'b"}, {"to": "7", "label": "ab'"}]}
    },
    "start": "0"
}
