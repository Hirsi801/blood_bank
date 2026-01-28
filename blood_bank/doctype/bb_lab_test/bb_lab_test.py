import frappe
from frappe.utils import now_datetime
from blood_bank.utils.stock import stock_entry_transfer, stock_entry_issue, get_company
from blood_bank.utils.audit import log

def validate_lab_test(doc, method=None):
    if doc.result not in ("PASS", "FAIL", "POSITIVE", "NEGATIVE"):
        frappe.throw("Invalid result.")

def on_submit_lab_test(doc, method=None):
    doc.db_set("finalized_on", now_datetime())
    doc.db_set("finalized_by", frappe.session.user)

    sample = frappe.get_doc("BB Sample", doc.sample)
    if sample.sample_type == "Donation":
        donation = frappe.get_doc("BB Donation", sample.donation)
        units = frappe.get_all("BB Blood Unit", filters={"donation": donation.name}, fields=["name"])
        settings = frappe.get_single("BB Settings")
        company = get_company()

        if doc.result in ("FAIL", "POSITIVE"):
            for u in units:
                unit = frappe.get_doc("BB Blood Unit", u.name)
                if unit.status in ("ISSUED", "DISCARDED"):
                    continue
                stock_entry_issue(unit.item_code, unit.serial_no, unit.warehouse, company)
                unit.status = "DISCARDED"
                unit.discard_reason = f"Screening failed: {doc.test_code} {doc.result}"
                unit.save(ignore_permissions=True)
            log("SCREEN_FAIL_DISCARD", "BB Lab Test", doc.name, f"Donation {donation.name} discarded")
        else:
            for u in units:
                unit = frappe.get_doc("BB Blood Unit", u.name)
                if unit.status != "QUARANTINE":
                    continue
                stock_entry_transfer(unit.item_code, unit.serial_no,
                                     settings.default_quarantine_warehouse, settings.default_available_warehouse, company)
                unit.status = "AVAILABLE"
                unit.warehouse = settings.default_available_warehouse
                unit.save(ignore_permissions=True)
            log("SCREEN_PASS_AVAILABLE", "BB Lab Test", doc.name, f"Donation {donation.name} released to available")

def on_cancel_lab_test(doc, method=None):
    log("LAB_TEST_CANCEL", "BB Lab Test", doc.name, "Lab test cancelled (no auto reverse)")
