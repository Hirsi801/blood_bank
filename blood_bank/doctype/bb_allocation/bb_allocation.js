frappe.ui.form.on("BB Allocation", {
  refresh(frm) {
    if (frm.doc.docstatus === 0) {
      frm.add_custom_button("Auto-Pick Compatible Units", async () => {
        const req = await frappe.db.get_doc("BB Blood Request", frm.doc.request);
        for (const c of (req.components || [])) {
          const units = await frappe.db.get_list("BB Blood Unit", {
            filters: { status: "AVAILABLE", component: c.component },
            fields: ["name"],
            order_by: "expiry_date asc",
            limit: c.qty || 1
          });
          units.forEach(u => frm.add_child("units", { blood_unit: u.name }));
        }
        frm.refresh_field("units");
      });
    }

    if (frm.doc.docstatus === 1) {
      frm.add_custom_button("Create Crossmatch", () => {
        frappe.new_doc("BB Crossmatch", { request: frm.doc.request, patient: frm.doc.patient, allocation: frm.doc.name });
      });
      frm.add_custom_button("Create Dispatch", () => {
        frappe.new_doc("BB Dispatch", { request: frm.doc.request, patient: frm.doc.patient, allocation: frm.doc.name });
      });
    }
  }
});
