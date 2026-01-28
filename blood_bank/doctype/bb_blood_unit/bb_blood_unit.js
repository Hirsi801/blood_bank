frappe.ui.form.on('BB Blood Unit',{refresh(frm){if(frm.doc.status==='QUARANTINE')frm.set_intro('Unit is in quarantine until screening passes.','orange');}});
