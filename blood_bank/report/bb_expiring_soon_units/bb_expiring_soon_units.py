import frappe
from frappe.utils import add_days, now_datetime

def execute(filters=None):
    s = frappe.get_single("BB Settings")
    days = int(s.expiring_soon_days or 7)
    cutoff = add_days(now_datetime(), days)

    columns = [
        {"label":"Unit","fieldname":"name","fieldtype":"Link","options":"BB Blood Unit","width":140},
        {"label":"Bag/Barcode","fieldname":"bag_barcode","fieldtype":"Data","width":160},
        {"label":"Component","fieldname":"component","fieldtype":"Data","width":120},
        {"label":"Group","fieldname":"grp","fieldtype":"Data","width":90},
        {"label":"Expiry","fieldname":"expiry_date","fieldtype":"Datetime","width":160},
        {"label":"Status","fieldname":"status","fieldtype":"Data","width":110},
        {"label":"Warehouse","fieldname":"warehouse","fieldtype":"Link","options":"Warehouse","width":180},
    ]

    data = frappe.db.sql(
        """
        select name, bag_barcode, component,
               concat(abo, ' ', rh) as grp,
               expiry_date, status, warehouse
        from `tabBB Blood Unit`
        where status in ('AVAILABLE','RESERVED') and expiry_date <= %s
        order by expiry_date asc
        """,
        (cutoff,),
        as_dict=1,
    )
    return columns, data
