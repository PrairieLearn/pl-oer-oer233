def generate(data):
    data["correct_answers"]["q"] = {
    "nodes": {
        "0": {"label": "0", "innerLabel": "11", "transitions": [{"to": "3", "label": "s'"}, {"to": "1", "label": "sh'"}, {"to": "2", "label": "sh"}]},
        "1": {"label": "1", "innerLabel": "00", "transitions": [{"to": "0", "label": "s"}, {"to": "3", "label": "s'"}]},
        "2": {"label": "2", "innerLabel": "10", "transitions": [{"to": "0", "label": "sh"}, {"to": "1", "label": "sh'"}, {"to": "3", "label": "s'"}]},
        "3": {"label": "3", "innerLabel": "01", "transitions": [{"to": "5", "label": "h'"}, {"to": "4", "label": "h"}]},
        "4": {"label": "4", "innerLabel": "11", "transitions": [{"to": "1", "label": "h'"}, {"to": "2", "label": "h"}]},
        "5": {"label": "5", "innerLabel": "00", "transitions": [{"to": "0", "label": "1"}]}
    },
    "start": "0"
}
