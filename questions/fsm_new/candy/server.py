def generate(data):
    data["correct_answers"]["q"] = {
    "nodes": {
        "0": {"label": "0", "innerLabel": "0", "transitions": [{"to": "0", "label": "d'n'+dn"}, {"to": "1", "label": "d'n"}, {"to": "2", "label": "dn'"}]},
        "1": {"label": "1", "innerLabel": "0", "transitions": [{"to": "1", "label": "d'n'+dn"}, {"to": "2", "label": "d'n"}, {"to": "3", "label": "dn'"}]},
        "2": {"label": "2", "innerLabel": "0", "transitions": [{"to": "2", "label": "d'n'+dn"}, {"to": "3", "label": "d'n"}, {"to": "4", "label": "dn'"}]},
        "3": {"label": "3", "innerLabel": "1", "transitions": [{"to": "0", "label": "d'n'+dn"}, {"to": "1", "label": "d'n"}, {"to": "2", "label": "dn'"}]},
        "4": {"label": "4", "innerLabel": "1", "transitions": [{"to": "1", "label": "d'n'+dn"}, {"to": "2", "label": "d'n"}, {"to": "3", "label": "dn'"}]}
    },
    "start": "0"
}
