import frappe
from frappe.model.document import Document

class BBCrossmatch(Document):
    def validate(self):
        if not self.units:
            alloc = frappe.get_doc("BB Allocation", self.allocation)
            for r in alloc.units:
                self.append("units", {"blood_unit": r.blood_unit, "result": "Pending"})

        results = [u.result for u in self.units]
        if results and all(r == "Compatible" for r in results):
            self.overall_result = "Compatible"
        elif any(r == "Incompatible" for r in results):
            self.overall_result = "Incompatible"
        else:
            self.overall_result = "Pending"
