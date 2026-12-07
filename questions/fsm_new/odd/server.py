def generate(data):
    data["correct_answers"]["q"] = {
    "nodes": {
        "0": {"label": "0", "innerLabel": "0", "transitions": [{"to": "0", "label": "i'"}, {"to": "1", "label": "i"}]},
        "1": {"label": "1", "innerLabel": "1", "transitions": [{"to": "1", "label": "i'"}, {"to": "0", "label": "i"}]}
    },
    "start": "0"
}
