frappe.ui.form.on("BB Blood Request", {
  refresh(frm) {
    if (frm.doc.docstatus === 1) {
      frm.add_custom_button("Allocate Units", () => {
        frappe.new_doc("BB Allocation", { request: frm.doc.name, patient: frm.doc.patient });
      });
      if (frm.doc.allocation) frm.add_custom_button("Open Allocation", () => frappe.set_route("Form", "BB Allocation", frm.doc.allocation));
      if (frm.doc.dispatch) frm.add_custom_button("Open Dispatch", () => frappe.set_route("Form", "BB Dispatch", frm.doc.dispatch));
    }
  }
});
