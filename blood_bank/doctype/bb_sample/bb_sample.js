frappe.ui.form.on("BB Sample", {
  refresh(frm) {
    frm.add_custom_button("Create Lab Test", () => {
      frappe.new_doc("BB Lab Test", { sample: frm.doc.name });
    });

    if (frm.doc.status === "Collected" && !frm.doc.received_by_lab_on) {
      frm.add_custom_button("Mark Received by Lab", () => {
        frm.set_value("received_by_lab_on", frappe.datetime.now_datetime());
        frm.set_value("status", "Received");
        frm.save();
      });
    }
  }
});
