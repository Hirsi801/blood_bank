import frappe
from frappe.model.document import Document
from frappe.utils import nowdate

class BBDonor(Document):
    def validate(self):
        self.is_deferred = 0
        today = nowdate()
        for d in (self.deferrals or []):
            if d.from_date and d.to_date and d.from_date <= today <= d.to_date:
                self.is_deferred = 1
                break
