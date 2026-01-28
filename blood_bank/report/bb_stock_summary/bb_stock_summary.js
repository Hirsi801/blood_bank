frappe.query_reports["BB Stock Summary"] = {
  filters: [
    { fieldname: "warehouse", label: "Warehouse", fieldtype: "Link", options: "Warehouse" },
    { fieldname: "status", label: "Status", fieldtype: "Select", options: "\nQUARANTINE\nAVAILABLE\nRESERVED\nISSUED\nDISCARDED" },
    { fieldname: "component", label: "Component", fieldtype: "Select", options: "\nPRBC\nPlatelets\nPlasma\nCryo\nWhole Blood" }
  ]
};
