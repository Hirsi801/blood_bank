from frappe import _

def get_data():
    return [
        {
            "label": _("Blood Bank"),
            "items": [
                {"type": "doctype", "name": "BB Patient"},
                {"type": "doctype", "name": "BB Donor"},
                {"type": "doctype", "name": "BB Donation"},
                {"type": "doctype", "name": "BB Blood Unit"},
                {"type": "doctype", "name": "BB Sample"},
                {"type": "doctype", "name": "BB Lab Test"},
                {"type": "doctype", "name": "BB Blood Request"},
                {"type": "doctype", "name": "BB Allocation"},
                {"type": "doctype", "name": "BB Crossmatch"},
                {"type": "doctype", "name": "BB Dispatch"},
                {"type": "doctype", "name": "BB Patient Blood"},
                {"type": "doctype", "name": "BB Settings"},
            ],
        }
    ]
