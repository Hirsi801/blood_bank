import frappe

def execute(filters=None):
    columns = [
        {"label":"Donation","fieldname":"donation","fieldtype":"Link","options":"BB Donation","width":140},
        {"label":"Sample","fieldname":"sample","fieldtype":"Link","options":"BB Sample","width":140},
        {"label":"Test","fieldname":"test","fieldtype":"Data","width":180},
        {"label":"Result","fieldname":"result","fieldtype":"Data","width":100},
        {"label":"Finalized On","fieldname":"finalized_on","fieldtype":"Datetime","width":160},
        {"label":"Discarded Units","fieldname":"discarded_units","fieldtype":"Int","width":130}
    ]

    data = frappe.db.sql(
        """
        select s.donation as donation,
               lt.sample as sample,
               concat(lt.test_code, ' - ', lt.test_name) as test,
               lt.result as result,
               lt.finalized_on as finalized_on,
               (select count(*) from `tabBB Blood Unit` u
                where u.donation=s.donation and u.status='DISCARDED') as discarded_units
        from `tabBB Lab Test` lt
        join `tabBB Sample` s on s.name = lt.sample
        where s.sample_type='Donation' and lt.docstatus=1
        order by lt.finalized_on desc
        """,
        as_dict=1,
    )
    return columns, data
