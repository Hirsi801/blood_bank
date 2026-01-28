frappe.ui.form.on("BB Dispatch", {
  refresh(frm) {
    if (frm.doc.docstatus === 1 && !frm.doc.sales_invoice) {
      frm.add_custom_button("Generate Invoice", async () => {
        const r = await frappe.call("blood_bank.doctype.bb_dispatch.bb_dispatch.make_sales_invoice", { dispatch: frm.doc.name });
        frappe.msgprint(`Sales Invoice created: ${r.message}`);
        frm.reload_doc();
      });
    }
    if (frm.doc.sales_invoice) {
      frm.add_custom_button("Open Sales Invoice", () => frappe.set_route("Form", "Sales Invoice", frm.doc.sales_invoice));
    }
  }
});
