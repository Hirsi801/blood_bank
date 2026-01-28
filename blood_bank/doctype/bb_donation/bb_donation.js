frappe.ui.form.on('BB Donation',{refresh(frm){if(frm.doc.sample){frm.add_custom_button('Open Sample',()=>frappe.set_route('Form','BB Sample',frm.doc.sample));}}});
