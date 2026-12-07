def generate(data):
    data["correct_answers"]["q"] = {
    "nodes": {
        "0": {"label": "0", "innerLabel": "0", "transitions": [{"to": "0", "label": "i'j'+ij"}, {"to": "1", "label": "ij'+i'j"}]},
        "1": {"label": "1", "innerLabel": "1", "transitions": [{"to": "1", "label": "i'j'+ij"}, {"to": "0", "label": "ij'+i'j"}]}
    },
    "start": "0"
}
