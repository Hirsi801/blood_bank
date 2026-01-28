import frappe
from frappe.utils import now_datetime

def log(action: str, ref_doctype: str, ref_name: str, details: str = ""):
    try:
        doc = frappe.get_doc({
            "doctype": "BB Audit Log",
            "action": action,
            "ref_doctype": ref_doctype,
            "ref_name": ref_name,
            "details": details,
            "user": frappe.session.user,
            "timestamp": now_datetime(),
        })
        doc.insert(ignore_permissions=True)
    except Exception:
        frappe.log_error(frappe.get_traceback(), "BB Audit Log Failure")
