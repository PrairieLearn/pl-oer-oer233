def generate(data):
    data["correct_answers"]["q"] = {
    "nodes": {
        "0": {"label": "0", "innerLabel": "0", "transitions": [{"to": "1", "label": "1"}]},
        "1": {"label": "1", "innerLabel": "0", "transitions": [{"to": "2", "label": "1"}]},
        "2": {"label": "2", "innerLabel": "1", "transitions": [{"to": "0", "label": "1"}]}
    },
    "start": "0"
}
