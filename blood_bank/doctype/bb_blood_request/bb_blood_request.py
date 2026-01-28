import frappe
from frappe.model.document import Document

class BBBloodRequest(Document):
    def validate(self):
        if not self.components:
            frappe.throw('Add at least one requested component.')
