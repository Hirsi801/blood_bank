import frappe
from blood_bank.utils.audit import log

def get_or_create_customer(patient_name: str) -> str:
    patient = frappe.get_doc("BB Patient", patient_name)
    if patient.customer:
        return patient.customer

    cust = frappe.get_doc({
        "doctype": "Customer",
        "customer_name": patient.full_name,
        "customer_type": "Individual",
    })
    cust.insert(ignore_permissions=True)
    patient.customer = cust.name
    patient.save(ignore_permissions=True)
    return cust.name

def create_sales_invoice_from_dispatch(dispatch_name: str) -> str:
    dispatch = frappe.get_doc("BB Dispatch", dispatch_name)
    customer = get_or_create_customer(dispatch.patient)

    item_qty = {}
    for u in dispatch.units:
        unit = frappe.get_doc("BB Blood Unit", u.blood_unit)
        item_code = unit.item_code
        item_qty[item_code] = item_qty.get(item_code, 0) + 1

    si = frappe.get_doc({
        "doctype": "Sales Invoice",
        "customer": customer,
        "due_date": frappe.utils.nowdate(),
        "remarks": f"Blood Bank Dispatch: {dispatch.name}",
        "items": [{"item_code": k, "qty": v} for k, v in item_qty.items()],
    })
    si.insert(ignore_permissions=True)
    si.submit()

    dispatch.sales_invoice = si.name
    dispatch.save(ignore_permissions=True)
    log("CREATE_SI", "BB Dispatch", dispatch.name, f"Sales Invoice {si.name}")
    return si.name
