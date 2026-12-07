def generate(data):
    data["correct_answers"]["q"] = {
    "nodes": {
        "0": {"label": "0", "innerLabel": "00", "transitions": [{"to": "0", "label": "et+e't'+et'"}, {"to": "1", "label": "e't"}]},
        "1": {"label": "1", "innerLabel": "00", "transitions": [{"to": "2", "label": "e't"}, {"to": "1", "label": "e't'"}, {"to": "0", "label": "et'+et"}]},
        "2": {"label": "2", "innerLabel": "01", "transitions": [{"to": "0", "label": "et"}, {"to": "3", "label": "e't"}, {"to": "2", "label": "et'+e't'"}]},
        "3": {"label": "3", "innerLabel": "01", "transitions": [{"to": "0", "label": "et"}, {"to": "4", "label": "e't"}, {"to": "3", "label": "e't'"}, {"to": "2", "label": "et'"}]},
        "4": {"label": "4", "innerLabel": "10", "transitions": [{"to": "0", "label": "et"}, {"to": "4", "label": "et'+e't+e't'"}]}
    },
    "start": "0"
}
