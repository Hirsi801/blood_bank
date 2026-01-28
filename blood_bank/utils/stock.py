import frappe

def ensure_serial_no(serial_no: str, item_code: str) -> str:
    if frappe.db.exists("Serial No", serial_no):
        return serial_no
    sn = frappe.get_doc({
        "doctype": "Serial No",
        "serial_no": serial_no,
        "item_code": item_code,
    })
    sn.insert(ignore_permissions=True)
    return sn.name

def stock_entry_transfer(item_code: str, serial_no: str, source_warehouse: str, target_warehouse: str, company: str, posting_date=None):
    se = frappe.get_doc({
        "doctype": "Stock Entry",
        "stock_entry_type": "Material Transfer",
        "company": company,
        "posting_date": (posting_date or frappe.utils.nowdate()),
        "posting_time": frappe.utils.nowtime(),
        "items": [{
            "item_code": item_code,
            "qty": 1,
            "s_warehouse": source_warehouse,
            "t_warehouse": target_warehouse,
            "serial_no": serial_no,
        }]
    })
    se.insert(ignore_permissions=True)
    se.submit()
    return se.name

def stock_entry_receive(item_code: str, serial_no: str, target_warehouse: str, company: str, posting_date=None):
    se = frappe.get_doc({
        "doctype": "Stock Entry",
        "stock_entry_type": "Material Receipt",
        "company": company,
        "posting_date": (posting_date or frappe.utils.nowdate()),
        "posting_time": frappe.utils.nowtime(),
        "items": [{
            "item_code": item_code,
            "qty": 1,
            "t_warehouse": target_warehouse,
            "serial_no": serial_no,
        }]
    })
    se.insert(ignore_permissions=True)
    se.submit()
    return se.name

def stock_entry_issue(item_code: str, serial_no: str, source_warehouse: str, company: str, posting_date=None):
    se = frappe.get_doc({
        "doctype": "Stock Entry",
        "stock_entry_type": "Material Issue",
        "company": company,
        "posting_date": (posting_date or frappe.utils.nowdate()),
        "posting_time": frappe.utils.nowtime(),
        "items": [{
            "item_code": item_code,
            "qty": 1,
            "s_warehouse": source_warehouse,
            "serial_no": serial_no,
        }]
    })
    se.insert(ignore_permissions=True)
    se.submit()
    return se.name

def get_company():
    return frappe.defaults.get_defaults().get("company") or frappe.db.get_single_value("Global Defaults", "default_company")
