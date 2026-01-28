import frappe
from frappe.utils import get_datetime, now_datetime
from blood_bank.utils.stock import stock_entry_issue, get_company
from blood_bank.utils.audit import log
from blood_bank.utils.billing import create_sales_invoice_from_dispatch

def validate_dispatch(doc, method=None):
    if not doc.units:
        alloc = frappe.get_doc("BB Allocation", doc.allocation)
        for r in alloc.units:
            doc.append("units", {"blood_unit": r.blood_unit})

    for r in doc.units:
        unit = frappe.get_doc("BB Blood Unit", r.blood_unit)
        if unit.status != "RESERVED":
            frappe.throw(f"Unit {unit.name} is not RESERVED.")
        if unit.reserved_for_patient != doc.patient or unit.reserved_for_request != doc.request:
            frappe.throw(f"Unit {unit.name} is reserved for a different patient/request.")
        if get_datetime(unit.expiry_date) <= now_datetime():
            frappe.throw(f"Unit {unit.name} is expired and cannot be issued.")

        r.component = unit.component
        r.abo = unit.abo
        r.rh = unit.rh
        r.bag_barcode = unit.bag_barcode

def on_submit_dispatch(doc, method=None):
    settings = frappe.get_single("BB Settings")
    company = get_company()

    for r in doc.units:
        unit = frappe.get_doc("BB Blood Unit", r.blood_unit)
        stock_entry_issue(unit.item_code, unit.serial_no, settings.default_reserved_warehouse, company)

        pb = frappe.get_doc({
            "doctype": "BB Patient Blood",
            "patient": doc.patient,
            "blood_unit": unit.name,
            "component": unit.component,
            "abo": unit.abo,
            "rh": unit.rh,
            "bag_barcode": unit.bag_barcode,
            "issued_on": doc.dispatch_datetime,
            "dispatch": doc.name,
        })
        pb.insert(ignore_permissions=True)

        unit.status = "ISSUED"
        unit.issued_to_patient = doc.patient
        unit.issued_dispatch = doc.name
        unit.reserved_for_patient = None
        unit.reserved_for_request = None
        unit.save(ignore_permissions=True)

    req = frappe.get_doc("BB Blood Request", doc.request)
    req.dispatch = doc.name
    req.save(ignore_permissions=True)

    log("DISPATCH_ISSUE", "BB Dispatch", doc.name, f"Issued {len(doc.units)} units")

def on_cancel_dispatch(doc, method=None):
    log("DISPATCH_CANCEL", "BB Dispatch", doc.name, "Dispatch cancelled (manual clinical reversal required)")

@frappe.whitelist()
def make_sales_invoice(dispatch: str):
    return create_sales_invoice_from_dispatch(dispatch)
