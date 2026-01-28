frappe.ui.form.on('BB Crossmatch',{refresh(frm){if(frm.doc.docstatus===0 && frm.doc.allocation && (!frm.doc.units||!frm.doc.units.length)){frm.reload_doc();}}});
