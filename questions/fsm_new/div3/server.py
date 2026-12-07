def generate(data):
    data["correct_answers"]["q"] = {
    "nodes": {
        "0": {"label": "0", "innerLabel": "1", "transitions": [{"to": "0", "label": "s'"}, {"to": "1", "label": "s"}]},
        "1": {"label": "1", "innerLabel": "0", "transitions": [{"to": "1", "label": "s'"}, {"to": "2", "label": "s"}]},
        "2": {"label": "2", "innerLabel": "0", "transitions": [{"to": "2", "label": "s'"}, {"to": "0", "label": "s"}]}
    },
    "start": "0"
}
