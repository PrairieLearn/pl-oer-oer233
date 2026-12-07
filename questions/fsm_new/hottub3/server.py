def generate(data):
    data["correct_answers"]["q"] = {
    "nodes": {
        "0": {"label": "0", "innerLabel": "00", "transitions": [{"to": "1", "label": "et'"}, {"to": "0", "label": "e'+t"}]},
        "1": {"label": "1", "innerLabel": "00", "transitions": [{"to": "1", "label": "et'"}, {"to": "2", "label": "te'"}, {"to": "0", "label": "te+t'e'"}]},
        "2": {"label": "2", "innerLabel": "01", "transitions": [{"to": "3", "label": "et'"}, {"to": "0", "label": "et"}, {"to": "2", "label": "e'"}]},
        "3": {"label": "3", "innerLabel": "01", "transitions": [{"to": "3", "label": "et'"}, {"to": "4", "label": "te'"}, {"to": "0", "label": "et"}, {"to": "2", "label": "e't'"}]},
        "4": {"label": "4", "innerLabel": "10", "transitions": [{"to": "2", "label": "et"}, {"to": "4", "label": "e'+t'"}]}
    },
    "start": "0"
}
