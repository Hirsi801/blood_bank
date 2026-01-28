import frappe

def execute(filters=None):
    filters = filters or {}
    columns = [
        {"label":"Component","fieldname":"component","fieldtype":"Data","width":120},
        {"label":"ABO","fieldname":"abo","fieldtype":"Data","width":60},
        {"label":"Rh","fieldname":"rh","fieldtype":"Data","width":80},
        {"label":"Status","fieldname":"status","fieldtype":"Data","width":110},
        {"label":"Warehouse","fieldname":"warehouse","fieldtype":"Link","options":"Warehouse","width":180},
        {"label":"Units","fieldname":"units","fieldtype":"Int","width":80},
    ]

    where = "1=1"
    params = {}
    if filters.get("warehouse"):
        where += " and warehouse=%(warehouse)s"
        params["warehouse"] = filters["warehouse"]
    if filters.get("status"):
        where += " and status=%(status)s"
        params["status"] = filters["status"]
    if filters.get("component"):
        where += " and component=%(component)s"
        params["component"] = filters["component"]

    data = frappe.db.sql(
        f"""
        select component, abo, rh, status, warehouse, count(*) as units
        from `tabBB Blood Unit`
        where {where}
        group by component, abo, rh, status, warehouse
        order by component, abo, rh, status, warehouse
        """,
        params,
        as_dict=1,
    )
    return columns, data
