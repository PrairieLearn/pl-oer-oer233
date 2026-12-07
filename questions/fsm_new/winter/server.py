def generate(data):
    data["correct_answers"]["q"] = {
    "nodes": {
        "0": {"label": "0", "innerLabel": "01", "transitions": [{"to": "1", "label": "b'"}, {"to": "2", "label": "a'b"}, {"to": "3", "label": "ab"}]},
        "1": {"label": "1", "innerLabel": "00", "transitions": [{"to": "1", "label": "a'b'"}, {"to": "0", "label": "ab'"}, {"to": "2", "label": "a'b"}, {"to": "3", "label": "ab"}]},
        "2": {"label": "2", "innerLabel": "00", "transitions": [{"to": "2", "label": "a'b"}, {"to": "0", "label": "b'"}, {"to": "5", "label": "ab"}]},
        "3": {"label": "3", "innerLabel": "00", "transitions": [{"to": "3", "label": "ab+a'b'"}, {"to": "0", "label": "ab'"}, {"to": "4", "label": "a'b"}]},
        "4": {"label": "4", "innerLabel": "00", "transitions": [{"to": "4", "label": "a'b"}, {"to": "5", "label": "a'b'+ab"}, {"to": "0", "label": "ab'"}]},
        "5": {"label": "5", "innerLabel": "10", "transitions": [{"to": "4", "label": "a'b"}, {"to": "0", "label": "ab'"}, {"to": "3", "label": "a'b'+ab"}]}
    },
    "start": "0"
}
