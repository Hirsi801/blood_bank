import frappe
from frappe.tests.utils import FrappeTestCase
from frappe.utils import now_datetime, nowdate

class TestBloodBankEndToEnd(FrappeTestCase):
    def setUp(self):
        frappe.set_user("Administrator")

    def test_flow_donation_to_dispatch(self):
        patient = frappe.get_doc({
            "doctype": "BB Patient",
            "full_name": "Test Patient",
            "abo": "A",
            "rh": "Positive",
        }).insert()

        donor = frappe.get_doc({
            "doctype": "BB Donor",
            "full_name": "Test Donor",
            "abo": "O",
            "rh": "Positive",
        }).insert()

        donation = frappe.get_doc({
            "doctype": "BB Donation",
            "donor": donor.name,
            "donation_datetime": now_datetime(),
            "planned_units": [{"bag_barcode": "BAG-0001", "component": "PRBC", "volume_ml": 450}],
        }).insert()
        donation.submit()

        unit = frappe.get_all("BB Blood Unit", filters={"donation": donation.name}, fields=["name","status"])[0]
        self.assertEqual(unit["status"], "QUARANTINE")

        sample = frappe.db.get_value("BB Donation", donation.name, "sample")
        lt = frappe.get_doc({
            "doctype": "BB Lab Test",
            "sample": sample,
            "test_code": "HIV",
            "test_name": "HIV",
            "result": "PASS",
        }).insert()
        lt.submit()

        unit_doc = frappe.get_doc("BB Blood Unit", unit["name"])
        self.assertEqual(unit_doc.status, "AVAILABLE")

        req = frappe.get_doc({
            "doctype":"BB Blood Request",
            "patient": patient.name,
            "priority":"Routine",
            "required_date": nowdate(),
            "components":[{"component":"PRBC","qty":1}],
        }).insert()
        req.submit()

        alloc = frappe.get_doc({
            "doctype":"BB Allocation",
            "request": req.name,
            "patient": patient.name,
            "units":[{"blood_unit": unit_doc.name}],
        }).insert()
        alloc.submit()

        unit_doc.reload()
        self.assertEqual(unit_doc.status, "RESERVED")

        dsp = frappe.get_doc({
            "doctype":"BB Dispatch",
            "request": req.name,
            "patient": patient.name,
            "allocation": alloc.name,
            "dispatch_datetime": now_datetime(),
            "units":[{"blood_unit": unit_doc.name}],
        }).insert()
        dsp.submit()

        unit_doc.reload()
        self.assertEqual(unit_doc.status, "ISSUED")
        self.assertTrue(frappe.db.exists("BB Patient Blood", {"patient": patient.name, "blood_unit": unit_doc.name}))
