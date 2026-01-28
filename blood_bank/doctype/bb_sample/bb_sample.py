import frappe
from frappe.model.document import Document

class BBSample(Document):
    def validate(self):
        if self.sample_type == "Patient" and not self.patient:
            frappe.throw("Patient is required for patient sample.")
        if self.sample_type == "Donation" and not self.donation:
            frappe.throw("Donation is required for donation sample.")
