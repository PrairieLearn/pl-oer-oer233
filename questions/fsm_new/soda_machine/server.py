def generate(data):
    data["correct_answers"]["q"] = {
    "nodes": {
        "0": {"label": "0", "innerLabel": "0", "transitions": [{"to": "1", "label": "nd'"}, {"to": "0", "label": "n'd'"}, {"to": "2", "label": "n'd"}, {"to": "3", "label": "nd"}]},
        "1": {"label": "1", "innerLabel": "0", "transitions": [{"to": "2", "label": "nd'"}, {"to": "1", "label": "n'd'"}, {"to": "3", "label": "n'd"}, {"to": "4", "label": "nd"}]},
        "2": {"label": "2", "innerLabel": "0", "transitions": [{"to": "2", "label": "n'd'"}, {"to": "3", "label": "nd'"}, {"to": "4", "label": "n'd"}, {"to": "5", "label": "nd"}]},
        "3": {"label": "3", "innerLabel": "0", "transitions": [{"to": "3", "label": "n'd'"}, {"to": "4", "label": "nd'"}, {"to": "5", "label": "n'd"}, {"to": "6", "label": "nd"}]},
        "4": {"label": "4", "innerLabel": "1", "transitions": [{"to": "0", "label": "n'd'"}, {"to": "1", "label": "nd'"}, {"to": "2", "label": "n'd"}, {"to": "3", "label": "nd"}]},
        "5": {"label": "5", "innerLabel": "1", "transitions": [{"to": "1", "label": "n'd'"}, {"to": "2", "label": "nd'"}, {"to": "3", "label": "n'd"}, {"to": "4", "label": "nd"}]},
        "6": {"label": "6", "innerLabel": "1", "transitions": [{"to": "2", "label": "n'd'"}, {"to": "3", "label": "nd'"}, {"to": "4", "label": "n'd"}, {"to": "5", "label": "nd"}]}
    },
    "start": "0"
}
