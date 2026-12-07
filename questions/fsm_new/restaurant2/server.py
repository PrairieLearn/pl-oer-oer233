def generate(data):
    data["correct_answers"]["q"] = {
    "nodes": {
        "0": {"label": "0", "innerLabel": "11", "transitions": [{"to": "0", "label": "sh+s'h'"}, {"to": "1", "label": "s'h"}, {"to": "3", "label": "sh'"}]},
        "1": {"label": "1", "innerLabel": "01", "transitions": [{"to": "0", "label": "sh"}, {"to": "2", "label": "s'"}, {"to": "3", "label": "sh'"}]},
        "2": {"label": "2", "innerLabel": "01", "transitions": [{"to": "4", "label": "1"}]},
        "3": {"label": "3", "innerLabel": "00", "transitions": [{"to": "3", "label": "h'"}, {"to": "0", "label": "sh"}, {"to": "1", "label": "s'h"}]},
        "4": {"label": "4", "innerLabel": "10", "transitions": [{"to": "4", "label": "s'h'"}, {"to": "0", "label": "sh"}, {"to": "3", "label": "sh'"}, {"to": "1", "label": "s'h"}]}
    },
    "start": "0"
}
