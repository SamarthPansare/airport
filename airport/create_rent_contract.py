"""
Create Rent Contract DocType to avoid conflict with ERPNext's Contract
Run: bench --site airport.local execute airport.create_rent_contract.create_rent_contract_doctype
"""

import frappe

def create_rent_contract_doctype():
    """Create Rent Contract DocType"""

    if frappe.db.exists("DocType", "Rent Contract"):
        print("Rent Contract already exists, skipping...")
        return

    doc = frappe.get_doc({
        "doctype": "DocType",
        "name": "Rent Contract",
        "module": "Airport Shops",
        "autoname": "format:CON-{YYYY}-####",
        "naming_rule": "Expression",
        "is_submittable": 1,
        "fields": [
            {
                "fieldname": "section_break_1",
                "label": "Contract Details",
                "fieldtype": "Section Break"
            },
            {
                "fieldname": "shop",
                "label": "Shop",
                "fieldtype": "Link",
                "options": "Shop",
                "reqd": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "tenant",
                "label": "Tenant",
                "fieldtype": "Link",
                "options": "Tenant",
                "reqd": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "column_break_1",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "status",
                "label": "Status",
                "fieldtype": "Select",
                "options": "Active\nExpired\nTerminated",
                "default": "Active",
                "reqd": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "section_break_2",
                "label": "Financial Details",
                "fieldtype": "Section Break"
            },
            {
                "fieldname": "rent_amount",
                "label": "Rent Amount",
                "fieldtype": "Currency",
                "fetch_from": "shop.monthly_rent",
                "reqd": 1
            },
            {
                "fieldname": "column_break_3",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "security_deposit",
                "label": "Security Deposit",
                "fieldtype": "Currency"
            },
            {
                "fieldname": "section_break_4",
                "label": "Contract Period",
                "fieldtype": "Section Break"
            },
            {
                "fieldname": "start_date",
                "label": "Start Date",
                "fieldtype": "Date",
                "reqd": 1
            },
            {
                "fieldname": "column_break_5",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "end_date",
                "label": "End Date",
                "fieldtype": "Date",
                "reqd": 1
            },
            {
                "fieldname": "section_break_5",
                "fieldtype": "Section Break"
            },
            {
                "fieldname": "amended_from",
                "label": "Amended From",
                "fieldtype": "Link",
                "options": "Rent Contract",
                "read_only": 1,
                "no_copy": 1
            }
        ],
        "permissions": [
            {
                "role": "System Manager",
                "read": 1,
                "write": 1,
                "create": 1,
                "delete": 1,
                "submit": 1,
                "cancel": 1,
                "amend": 1
            }
        ]
    })
    doc.insert(ignore_permissions=True)

    print("✓ Created Rent Contract DocType")

    # Now update Rent Payment to use Rent Contract
    update_rent_payment_contract_field()


def update_rent_payment_contract_field():
    """Update Rent Payment to link to Rent Contract instead of Contract"""

    print("Updating Rent Payment contract field...")

    doc = frappe.get_doc("DocType", "Rent Payment")

    # Find the contract field
    for field in doc.fields:
        if field.fieldname == "contract":
            field.options = "Rent Contract"
            break

    doc.save(ignore_permissions=True)
    frappe.db.commit()

    print("✓ Updated Rent Payment to use Rent Contract")
