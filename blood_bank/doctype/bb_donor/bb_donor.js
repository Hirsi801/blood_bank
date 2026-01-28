frappe.ui.form.on('BB Donor',{refresh(frm){if(frm.doc.is_deferred){frm.set_intro('Donor is currently deferred.','orange');}}});
