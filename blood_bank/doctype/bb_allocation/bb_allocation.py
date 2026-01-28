import frappe
from frappe.utils import get_datetime, now_datetime
from blood_bank.utils.compat import is_compatible
from blood_bank.utils.stock import stock_entry_transfer, get_company
from blood_bank.utils.audit import log

def validate_allocation(doc, method=None):
    if not doc.units:
        frappe.throw("Add at least one unit to reserve.")
    patient = frappe.get_doc("BB Patient", doc.patient)

    for r in doc.units:
        unit = frappe.get_doc("BB Blood Unit", r.blood_unit)
        if unit.status != "AVAILABLE":
            frappe.throw(f"Unit {unit.name} is not AVAILABLE.")
        if get_datetime(unit.expiry_date) <= now_datetime():
            frappe.throw(f"Unit {unit.name} is expired and cannot be reserved.")
        if not is_compatible(patient.abo, patient.rh, unit.abo, unit.rh):
            frappe.throw(f"Unit {unit.name} is not compatible with patient ({patient.abo} {patient.rh}).")

        r.component = unit.component
        r.abo = unit.abo
        r.rh = unit.rh

def on_submit_allocation(doc, method=None):
    settings = frappe.get_single("BB Settings")
    company = get_company()

    for r in doc.units:
        unit = frappe.get_doc("BB Blood Unit", r.blood_unit)
        stock_entry_transfer(unit.item_code, unit.serial_no,
                             settings.default_available_warehouse, settings.default_reserved_warehouse, company)
        unit.status = "RESERVED"
        unit.warehouse = settings.default_reserved_warehouse
        unit.reserved_for_patient = doc.patient
        unit.reserved_for_request = doc.request
        unit.save(ignore_permissions=True)

    req = frappe.get_doc("BB Blood Request", doc.request)
    req.allocation = doc.name
    req.save(ignore_permissions=True)

    log("ALLOCATE_RESERVE", "BB Allocation", doc.name, f"Reserved {len(doc.units)} units")

def on_cancel_allocation(doc, method=None):
    settings = frappe.get_single("BB Settings")
    company = get_company()

    for r in doc.units:
        unit = frappe.get_doc("BB Blood Unit", r.blood_unit)
        if unit.status != "RESERVED":
            continue
        stock_entry_transfer(unit.item_code, unit.serial_no,
                             settings.default_reserved_warehouse, settings.default_available_warehouse, company)
        unit.status = "AVAILABLE"
        unit.warehouse = settings.default_available_warehouse
        unit.reserved_for_patient = None
        unit.reserved_for_request = None
        unit.save(ignore_permissions=True)

    doc.db_set("status", "CANCELLED")
    log("ALLOCATION_CANCEL", "BB Allocation", doc.name, "Reservation cancelled and returned to available")
