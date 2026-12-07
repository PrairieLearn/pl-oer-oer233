def generate(data):
    data["correct_answers"]["q"] = {
    "nodes": {
        "0": {"label": "0", "innerLabel": "11", "transitions": [{"to": "5", "label": "sh'"}, {"to": "1", "label": "sh+s'h'"}, {"to": "3", "label": "hs'"}]},
        "1": {"label": "1", "innerLabel": "01", "transitions": [{"to": "0", "label": "sh+s'h'"}, {"to": "2", "label": "hs'"}, {"to": "4", "label": "sh'"}]},
        "2": {"label": "2", "innerLabel": "10", "transitions": [{"to": "1", "label": "sh"}, {"to": "5", "label": "sh'"}, {"to": "3", "label": "s'"}]},
        "3": {"label": "3", "innerLabel": "01", "transitions": [{"to": "2", "label": "s'"}, {"to": "0", "label": "sh"}, {"to": "4", "label": "sh'"}]},
        "4": {"label": "4", "innerLabel": "00", "transitions": [{"to": "5", "label": "h'"}, {"to": "1", "label": "sh"}, {"to": "3", "label": "s'h"}]},
        "5": {"label": "5", "innerLabel": "01", "transitions": [{"to": "4", "label": "h'"}, {"to": "0", "label": "sh"}, {"to": "2", "label": "s'h"}]}
    },
    "start": "0"
}
