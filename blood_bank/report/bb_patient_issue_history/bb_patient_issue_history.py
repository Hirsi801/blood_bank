import frappe

def execute(filters=None):
    filters = filters or {}
    columns = [
        {"label":"Issued On","fieldname":"issued_on","fieldtype":"Datetime","width":160},
        {"label":"Patient","fieldname":"patient","fieldtype":"Link","options":"BB Patient","width":140},
        {"label":"Unit","fieldname":"blood_unit","fieldtype":"Link","options":"BB Blood Unit","width":140},
        {"label":"Component","fieldname":"component","fieldtype":"Data","width":120},
        {"label":"Group","fieldname":"grp","fieldtype":"Data","width":90},
        {"label":"Dispatch","fieldname":"dispatch","fieldtype":"Link","options":"BB Dispatch","width":140},
        {"label":"Invoice","fieldname":"sales_invoice","fieldtype":"Link","options":"Sales Invoice","width":140},
    ]

    where = "1=1"
    params = {}
    if filters.get("patient"):
        where += " and patient=%(patient)s"
        params["patient"] = filters["patient"]

    data = frappe.db.sql(
        f"""
        select issued_on, patient, blood_unit, component,
               concat(abo,' ',rh) as grp,
               dispatch, sales_invoice
        from `tabBB Patient Blood`
        where {where}
        order by issued_on desc
        """,
        params,
        as_dict=1,
    )
    return columns, data
