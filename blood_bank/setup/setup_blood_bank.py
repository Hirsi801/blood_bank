import frappe
import json
from blood_bank.utils.compat import default_compatibility_rules

WAREHOUSES = [
    "BB - Quarantine",
    "BB - Available",
    "BB - Reserved",
]

COMPONENT_ITEMS = [
    ("BB-PRBC", "Packed Red Blood Cells (PRBC)"),
    ("BB-PLT", "Platelets"),
    ("BB-PLASMA", "Plasma (FFP)"),
    ("BB-CRYO", "Cryoprecipitate"),
    ("BB-WB", "Whole Blood"),
]

def setup_blood_bank():
    frappe.flags.in_install = True
    _ensure_warehouses()
    _ensure_items()
    _ensure_settings()
    frappe.flags.in_install = False

def _ensure_warehouses():
    company = frappe.defaults.get_defaults().get("company") or frappe.db.get_single_value("Global Defaults", "default_company")
    if not company or not frappe.db.exists("Company", company):
        return

    parent_warehouse = frappe.db.get_value("Warehouse", {"company": company, "is_group": 1}, "name")
    if not parent_warehouse:
        parent_warehouse = f"Blood Bank - {company}"
        if not frappe.db.exists("Warehouse", parent_warehouse):
            wh = frappe.get_doc({
                "doctype": "Warehouse",
                "warehouse_name": "Blood Bank",
                "company": company,
                "is_group": 1,
            })
            wh.insert(ignore_permissions=True)
            parent_warehouse = wh.name

    for wh_name in WAREHOUSES:
        if not frappe.db.exists("Warehouse", wh_name):
            wh = frappe.get_doc({
                "doctype": "Warehouse",
                "warehouse_name": wh_name.replace("BB - ", ""),
                "parent_warehouse": parent_warehouse,
                "company": company,
                "is_group": 0,
            })
            wh.insert(ignore_permissions=True)

def _ensure_items():
    if not frappe.db.exists("Item Group", "Blood Bank"):
        ig = frappe.get_doc({
            "doctype": "Item Group",
            "item_group_name": "Blood Bank",
            "is_group": 0,
        })
        ig.insert(ignore_permissions=True)

    for code, name in COMPONENT_ITEMS:
        if not frappe.db.exists("Item", code):
            item = frappe.get_doc({
                "doctype": "Item",
                "item_code": code,
                "item_name": name,
                "item_group": "Blood Bank",
                "stock_uom": "Nos",
                "is_stock_item": 1,
                "has_serial_no": 1,
                "include_item_in_manufacturing": 0,
            })
            item.insert(ignore_permissions=True)

def _ensure_settings():
    if not frappe.db.exists("BB Settings", "BB Settings"):
        settings = frappe.get_doc({
            "doctype": "BB Settings",
            "default_quarantine_warehouse": "BB - Quarantine",
            "default_available_warehouse": "BB - Available",
            "default_reserved_warehouse": "BB - Reserved",
            "expiring_soon_days": 7,
            "expiry_rules_json": json.dumps({
                "PRBC": 42,
                "Platelets": 5,
                "Plasma": 365,
                "Cryo": 365,
                "Whole Blood": 35
            }, indent=2),
            "compatibility_rules_json": default_compatibility_rules(),
        })
        settings.insert(ignore_permissions=True)
    else:
        s = frappe.get_doc("BB Settings", "BB Settings")
        changed = False
        for k, v in {
            "default_quarantine_warehouse": "BB - Quarantine",
            "default_available_warehouse": "BB - Available",
            "default_reserved_warehouse": "BB - Reserved",
        }.items():
            if not s.get(k):
                s.set(k, v); changed = True
        if not s.get("compatibility_rules_json"):
            s.compatibility_rules_json = default_compatibility_rules(); changed = True
        if changed:
            s.save(ignore_permissions=True)
