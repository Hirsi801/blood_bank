import json
import frappe

def default_compatibility_rules() -> str:
    rules = {
        "A": ["A", "AB"],
        "B": ["B", "AB"],
        "AB": ["AB"],
        "O": ["A", "B", "AB", "O"],
    }
    rh_rules = {
        "Negative": ["Negative", "Positive"],
        "Positive": ["Positive"],
    }
    return json.dumps({"abo": rules, "rh": rh_rules}, indent=2)

def get_rules():
    s = frappe.get_single("BB Settings")
    try:
        return json.loads(s.compatibility_rules_json or "{}")
    except Exception:
        return json.loads(default_compatibility_rules())

def is_compatible(patient_abo: str, patient_rh: str, unit_abo: str, unit_rh: str) -> bool:
    r = get_rules()
    abo_ok = patient_abo in (r.get("abo", {}).get(unit_abo, []) or [])
    rh_ok = patient_rh in (r.get("rh", {}).get(unit_rh, []) or [])
    return bool(abo_ok and rh_ok)
