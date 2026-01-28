import frappe
from blood_bank.utils.stock import ensure_serial_no, stock_entry_receive, get_company
from blood_bank.utils.audit import log

COMPONENT_TO_ITEM = {
    "PRBC": "BB-PRBC",
    "Platelets": "BB-PLT",
    "Plasma": "BB-PLASMA",
    "Cryo": "BB-CRYO",
    "Whole Blood": "BB-WB",
}

def validate_donation(doc, method=None):
    donor = frappe.get_doc("BB Donor", doc.donor)
    if donor.is_deferred:
        frappe.throw("Donor is currently deferred; donation cannot be recorded.")
    if not doc.planned_units:
        frappe.throw("Add at least one planned unit (bag/barcode + component).")

def on_submit_donation(doc, method=None):
    if doc.units_created:
        return

    settings = frappe.get_single("BB Settings")
    wh = settings.default_quarantine_warehouse
    company = get_company()

    donor = frappe.get_doc("BB Donor", doc.donor)

    sample = frappe.get_doc({
        "doctype": "BB Sample",
        "sample_type": "Donation",
        "donation": doc.name,
        "donor": doc.donor,
        "collected_on": doc.donation_datetime,
        "status": "Collected",
    })
    sample.insert(ignore_permissions=True)

    for row in doc.planned_units:
        item_code = COMPONENT_TO_ITEM[row.component]
        serial_no = row.bag_barcode.strip()
        ensure_serial_no(serial_no, item_code)

        unit = frappe.get_doc({
            "doctype": "BB Blood Unit",
            "bag_barcode": row.bag_barcode.strip(),
            "serial_no": serial_no,
            "item_code": item_code,
            "component": row.component,
            "abo": donor.abo,
            "rh": donor.rh,
            "volume_ml": row.volume_ml or 0,
            "collection_date": doc.donation_datetime,
            "donation": doc.name,
            "status": "QUARANTINE",
            "warehouse": wh,
            "sample": sample.name,
        })
        unit.set_expiry_from_rules()
        unit.insert(ignore_permissions=True)

        stock_entry_receive(item_code=item_code, serial_no=serial_no, target_warehouse=wh, company=company)

    doc.db_set("sample", sample.name)
    doc.db_set("units_created", 1)

    log("DONATION_SUBMIT", "BB Donation", doc.name, "Units created in quarantine")

def on_cancel_donation(doc, method=None):
    log("DONATION_CANCEL", "BB Donation", doc.name, "Donation cancelled (manual unit handling required)")
