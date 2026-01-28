app_name = "blood_bank"
app_title = "Blood Bank"
app_publisher = "Blood Bank"
app_description = "Blood Bank Management for ERPNext/Frappe"
app_email = "dev@example.com"
app_license = "MIT"

fixtures = [
    {"dt": "Role", "filters": [["name", "in", [
        "BB Admin","BB Front Desk","BB Lab Tech","BB Sample Collector",
        "BB Storekeeper","BB Dispatcher","BB Billing","BB Doctor/Requester"
    ]]]},
    {"dt": "Workflow", "filters": [["workflow_name", "in", [
        "BB Donation Workflow","BB Blood Request Workflow"
    ]]]},
    {"dt": "Print Format", "filters": [["name", "in", [
        "BB Dispatch Note","BB Blood Request Form"
    ]]]},
]

after_install = "blood_bank.install.after_install"
after_migrate = "blood_bank.install.after_migrate"

doc_events = {
    "BB Donation": {
        "validate": "blood_bank.doctype.bb_donation.bb_donation.validate_donation",
        "on_submit": "blood_bank.doctype.bb_donation.bb_donation.on_submit_donation",
        "on_cancel": "blood_bank.doctype.bb_donation.bb_donation.on_cancel_donation",
    },
    "BB Lab Test": {
        "validate": "blood_bank.doctype.bb_lab_test.bb_lab_test.validate_lab_test",
        "on_submit": "blood_bank.doctype.bb_lab_test.bb_lab_test.on_submit_lab_test",
        "on_cancel": "blood_bank.doctype.bb_lab_test.bb_lab_test.on_cancel_lab_test",
    },
    "BB Allocation": {
        "validate": "blood_bank.doctype.bb_allocation.bb_allocation.validate_allocation",
        "on_submit": "blood_bank.doctype.bb_allocation.bb_allocation.on_submit_allocation",
        "on_cancel": "blood_bank.doctype.bb_allocation.bb_allocation.on_cancel_allocation",
    },
    "BB Dispatch": {
        "validate": "blood_bank.doctype.bb_dispatch.bb_dispatch.validate_dispatch",
        "on_submit": "blood_bank.doctype.bb_dispatch.bb_dispatch.on_submit_dispatch",
        "on_cancel": "blood_bank.doctype.bb_dispatch.bb_dispatch.on_cancel_dispatch",
    },
}
