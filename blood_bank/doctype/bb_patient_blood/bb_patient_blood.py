import frappe
from frappe.model.document import Document

class BBPatientBlood(Document):
    def validate(self):
        if frappe.db.exists("BB Patient Blood", {"blood_unit": self.blood_unit, "name": ["!=", self.name]}):
            frappe.throw("This blood unit has already been issued.")
