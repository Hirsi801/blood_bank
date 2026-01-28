frappe.ui.form.on("BB Patient", {
  refresh(frm) {
    frm.add_custom_button("Issue History Report", () => {
      frappe.set_route("query-report", "BB Patient Issue History", { patient: frm.doc.name });
    });
    frm.trigger("render_traceability");
  },

  async render_traceability(frm) {
    const r = await frappe.call("blood_bank.doctype.bb_patient.bb_patient.get_patient_traceability", {
      patient: frm.doc.name
    });

    const issued = (r.message.issued || []).map(row => {
      return `<tr>
        <td>${frappe.utils.escape_html(row.issued_on || "")}</td>
        <td>${frappe.utils.escape_html(row.component || "")}</td>
        <td>${frappe.utils.escape_html((row.abo || "") + " " + (row.rh || ""))}</td>
        <td>${frappe.utils.escape_html(row.bag_barcode || row.blood_unit || "")}</td>
        <td>${row.dispatch ? `<a href="/app/bb-dispatch/${row.dispatch}">${row.dispatch}</a>` : ""}</td>
        <td>${row.sales_invoice ? `<a href="/app/sales-invoice/${row.sales_invoice}">${row.sales_invoice}</a>` : ""}</td>
      </tr>`;
    }).join("");

    const reserved = (r.message.reserved || []).map(row => {
      return `<tr>
        <td>${frappe.utils.escape_html(row.reserved_on || "")}</td>
        <td>${frappe.utils.escape_html(row.component || "")}</td>
        <td>${frappe.utils.escape_html((row.abo || "") + " " + (row.rh || ""))}</td>
        <td>${frappe.utils.escape_html(row.bag_barcode || row.blood_unit || "")}</td>
        <td>${row.allocation ? `<a href="/app/bb-allocation/${row.allocation}">${row.allocation}</a>` : ""}</td>
        <td>${row.request ? `<a href="/app/bb-blood-request/${row.request}">${row.request}</a>` : ""}</td>
      </tr>`;
    }).join("");

    frm.fields_dict.issued_units_html.$wrapper.html(`
      <div class="table-responsive">
        <table class="table table-bordered">
          <thead><tr><th>Date/Time</th><th>Component</th><th>Group</th><th>Bag/Barcode</th><th>Dispatch</th><th>Invoice</th></tr></thead>
          <tbody>${issued || "<tr><td colspan='6'>No issued units</td></tr>"}</tbody>
        </table>
      </div>
    `);

    frm.fields_dict.reserved_units_html.$wrapper.html(`
      <div class="table-responsive">
        <table class="table table-bordered">
          <thead><tr><th>Reserved On</th><th>Component</th><th>Group</th><th>Bag/Barcode</th><th>Allocation</th><th>Request</th></tr></thead>
          <tbody>${reserved || "<tr><td colspan='6'>No reserved units</td></tr>"}</tbody>
        </table>
      </div>
    `);
  }
});
