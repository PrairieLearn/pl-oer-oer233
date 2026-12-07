def generate(data):
    data["correct_answers"]["q"] = {
    "nodes": {
        "0": {"label": "0", "innerLabel": "00", "transitions": [{"to": "4", "label": "te"}, {"to": "0", "label": "(te)'"}]},
        "1": {"label": "1", "innerLabel": "01", "transitions": [{"to": "4", "label": "te"}, {"to": "0", "label": "te'"}, {"to": "2", "label": "t'"}]},
        "2": {"label": "2", "innerLabel": "01", "transitions": [{"to": "4", "label": "te"}, {"to": "1", "label": "te'"}, {"to": "2", "label": "t'"}]},
        "3": {"label": "3", "innerLabel": "10", "transitions": [{"to": "4", "label": "(te')'"}, {"to": "2", "label": "te'"}]},
        "4": {"label": "4", "innerLabel": "10", "transitions": [{"to": "4", "label": "(te')'"}, {"to": "3", "label": "te'"}]}
    },
    "start": "0"
}
