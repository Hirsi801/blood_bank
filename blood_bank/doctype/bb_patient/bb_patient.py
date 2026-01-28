import frappe
from frappe.model.document import Document

class BBPatient(Document):
    pass

@frappe.whitelist()
def get_patient_traceability(patient: str):
    issued = frappe.get_all(
        "BB Patient Blood",
        filters={"patient": patient},
        fields=["blood_unit","component","abo","rh","bag_barcode","issued_on","dispatch","sales_invoice"],
        order_by="issued_on desc",
        limit=50,
    )
    reserved = frappe.db.sql(
        """
        select u.blood_unit, bu.component, bu.abo, bu.rh, bu.bag_barcode, a.name as allocation, a.request, a.modified as reserved_on
        from `tabBB Allocation Unit` u
        join `tabBB Allocation` a on a.name = u.parent
        join `tabBB Blood Unit` bu on bu.name = u.blood_unit
        where a.patient=%s and a.docstatus=1 and a.status='RESERVED'
        order by a.modified desc
        limit 50
        """,
        (patient,),
        as_dict=1,
    )
    return {"issued": issued, "reserved": reserved}
