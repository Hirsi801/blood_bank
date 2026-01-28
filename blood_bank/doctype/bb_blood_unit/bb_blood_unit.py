import json
import frappe
from frappe.model.document import Document
from frappe.utils import get_datetime, add_days

class BBBloodUnit(Document):
    def set_expiry_from_rules(self):
        s = frappe.get_single("BB Settings")
        try:
            rules = json.loads(s.expiry_rules_json or "{}")
        except Exception:
            rules = {}
        days = int(rules.get(self.component, 0) or 0)
        self.expiry_date = add_days(get_datetime(self.collection_date), days)

    def validate(self):
        if self.expiry_date and self.collection_date and get_datetime(self.expiry_date) <= get_datetime(self.collection_date):
            frappe.throw("Expiry date must be after collection date.")

@frappe.whitelist()
def unit_quick_status(unit: str):
    u = frappe.get_doc("BB Blood Unit", unit)
    return {"status": u.status, "warehouse": u.warehouse, "expiry_date": u.expiry_date}
