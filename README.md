# Blood Bank (blood_bank) – ERPNext/Frappe App

Install:
```bash
bench get-app /path/to/blood_bank   # or place under bench/apps
bench --site <site> install-app blood_bank
bench --site <site> migrate
```

This app provides a Blood Bank Management system with:
- Donation → Units (QUARANTINE) → Lab screening → AVAILABLE / DISCARDED
- Patient request → Allocation (RESERVED) → Dispatch/Issue (ISSUED)
- ERPNext Stock integration using Serial No + Warehouse segregation
- Billing via Sales Invoice from Dispatch
- Patient traceability via BB Patient Blood + BB Allocation
