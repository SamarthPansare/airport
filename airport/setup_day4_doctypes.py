"""
Script to create Day 4 DocTypes as if created through Frappe UI
Run: bench --site airport.local execute airport.setup_day4_doctypes.create_all_doctypes
"""

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

def create_crew_member_doctype():
    """Create Crew Member child table DocType"""
    if frappe.db.exists("DocType", "Crew Member"):
        print("Crew Member already exists, skipping...")
        return

    doc = frappe.get_doc({
        "doctype": "DocType",
        "name": "Crew Member",
        "module": "Airport",
        "istable": 1,
        "editable_grid": 1,
        "fields": [
            {
                "fieldname": "crew_name",
                "label": "Crew Name",
                "fieldtype": "Data",
                "reqd": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "employee_id",
                "label": "Employee ID",
                "fieldtype": "Link",
                "options": "Employee",
                "in_list_view": 1
            },
            {
                "fieldname": "role",
                "label": "Role",
                "fieldtype": "Select",
                "options": "Pilot\nCo-Pilot\nFlight Attendant\nFlight Engineer",
                "reqd": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "is_captain",
                "label": "Is Captain",
                "fieldtype": "Check",
                "default": "0",
                "in_list_view": 1
            }
        ],
        "permissions": []
    })
    doc.insert(ignore_permissions=True)
    print("✓ Created Crew Member DocType")


def update_airplane_flight_doctype():
    """Add crew_assignments and gate_number fields to Airplane Flight"""
    print("Updating Airplane Flight DocType...")

    doc = frappe.get_doc("DocType", "Airplane Flight")

    # Check if fields already exist
    existing_fields = [f.fieldname for f in doc.fields]

    if "crew_section" not in existing_fields:
        # Append crew section
        doc.append("fields", {
            "fieldname": "crew_section",
            "label": "Crew Details",
            "fieldtype": "Section Break"
        })

        doc.append("fields", {
            "fieldname": "crew_assignments",
            "label": "Crew Assignments",
            "fieldtype": "Table",
            "options": "Crew Member"
        })

        # Append gate section
        doc.append("fields", {
            "fieldname": "gate_section",
            "label": "Gate Information",
            "fieldtype": "Section Break"
        })

        doc.append("fields", {
            "fieldname": "gate_number",
            "label": "Gate Number",
            "fieldtype": "Data"
        })

        doc.save(ignore_permissions=True)
        print("✓ Updated Airplane Flight with crew and gate fields")
    else:
        print("Airplane Flight already has the fields, skipping...")


def update_airplane_ticket_doctype():
    """Add gate_number field to Airplane Ticket"""
    print("Updating Airplane Ticket DocType...")

    doc = frappe.get_doc("DocType", "Airplane Ticket")

    # Check if field already exists
    existing_fields = [f.fieldname for f in doc.fields]

    if "gate_number" not in existing_fields:
        # Append gate_number field
        doc.append("fields", {
            "fieldname": "gate_number",
            "label": "Gate Number",
            "fieldtype": "Data",
            "fetch_from": "flight.gate_number",
            "read_only": 1
        })

        doc.save(ignore_permissions=True)
        print("✓ Updated Airplane Ticket with gate_number field")
    else:
        print("Airplane Ticket already has gate_number field, skipping...")


def create_airport_shops_module():
    """Create Airport Shops module"""
    if not frappe.db.exists("Module Def", "Airport Shops"):
        doc = frappe.get_doc({
            "doctype": "Module Def",
            "module_name": "Airport Shops",
            "app_name": "airport"
        })
        doc.insert(ignore_permissions=True)
        print("✓ Created Airport Shops module")
    else:
        print("Airport Shops module already exists, skipping...")


def create_shop_type_doctype():
    """Create Shop Type DocType"""
    if frappe.db.exists("DocType", "Shop Type"):
        print("Shop Type already exists, skipping...")
        return

    doc = frappe.get_doc({
        "doctype": "DocType",
        "name": "Shop Type",
        "module": "Airport Shops",
        "autoname": "field:type_name",
        "naming_rule": "By fieldname",
        "fields": [
            {
                "fieldname": "type_name",
                "label": "Type Name",
                "fieldtype": "Data",
                "reqd": 1,
                "unique": 1
            },
            {
                "fieldname": "enabled",
                "label": "Enabled",
                "fieldtype": "Check",
                "default": "1"
            },
            {
                "fieldname": "section_break_1",
                "fieldtype": "Section Break"
            },
            {
                "fieldname": "description",
                "label": "Description",
                "fieldtype": "Text"
            }
        ],
        "permissions": [
            {
                "role": "System Manager",
                "read": 1,
                "write": 1,
                "create": 1,
                "delete": 1
            }
        ]
    })
    doc.insert(ignore_permissions=True)
    print("✓ Created Shop Type DocType")


def create_shop_floor_doctype():
    """Create Shop Floor DocType"""
    if frappe.db.exists("DocType", "Shop Floor"):
        print("Shop Floor already exists, skipping...")
        return

    doc = frappe.get_doc({
        "doctype": "DocType",
        "name": "Shop Floor",
        "module": "Airport Shops",
        "autoname": "field:floor_name",
        "naming_rule": "By fieldname",
        "fields": [
            {
                "fieldname": "floor_name",
                "label": "Floor Name",
                "fieldtype": "Data",
                "reqd": 1,
                "unique": 1
            },
            {
                "fieldname": "airport",
                "label": "Airport",
                "fieldtype": "Link",
                "options": "Airport",
                "reqd": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "column_break_1",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "enabled",
                "label": "Enabled",
                "fieldtype": "Check",
                "default": "1"
            },
            {
                "fieldname": "section_break_2",
                "fieldtype": "Section Break"
            },
            {
                "fieldname": "description",
                "label": "Description",
                "fieldtype": "Text"
            }
        ],
        "permissions": [
            {
                "role": "System Manager",
                "read": 1,
                "write": 1,
                "create": 1,
                "delete": 1
            }
        ]
    })
    doc.insert(ignore_permissions=True)
    print("✓ Created Shop Floor DocType")


def create_tenant_doctype():
    """Create Tenant DocType"""
    if frappe.db.exists("DocType", "Tenant"):
        print("Tenant already exists, skipping...")
        return

    doc = frappe.get_doc({
        "doctype": "DocType",
        "name": "Tenant",
        "module": "Airport Shops",
        "autoname": "field:tenant_name",
        "naming_rule": "By fieldname",
        "fields": [
            {
                "fieldname": "tenant_name",
                "label": "Tenant Name",
                "fieldtype": "Data",
                "reqd": 1,
                "unique": 1
            },
            {
                "fieldname": "company_name",
                "label": "Company Name",
                "fieldtype": "Data"
            },
            {
                "fieldname": "section_break_1",
                "label": "Contact Information",
                "fieldtype": "Section Break"
            },
            {
                "fieldname": "contact_person",
                "label": "Contact Person",
                "fieldtype": "Data",
                "reqd": 1
            },
            {
                "fieldname": "email",
                "label": "Email",
                "fieldtype": "Data",
                "reqd": 1,
                "unique": 1
            },
            {
                "fieldname": "column_break_2",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "phone_number",
                "label": "Phone Number",
                "fieldtype": "Data",
                "reqd": 1
            },
            {
                "fieldname": "section_break_3",
                "fieldtype": "Section Break"
            },
            {
                "fieldname": "address",
                "label": "Address",
                "fieldtype": "Text"
            }
        ],
        "permissions": [
            {
                "role": "System Manager",
                "read": 1,
                "write": 1,
                "create": 1,
                "delete": 1
            }
        ]
    })
    doc.insert(ignore_permissions=True)
    print("✓ Created Tenant DocType")


def create_shop_doctype():
    """Create Shop DocType"""
    if frappe.db.exists("DocType", "Shop"):
        print("Shop already exists, skipping...")
        return

    doc = frappe.get_doc({
        "doctype": "DocType",
        "name": "Shop",
        "module": "Airport Shops",
        "autoname": "field:shop_number",
        "naming_rule": "By fieldname",
        "fields": [
            {
                "fieldname": "shop_number",
                "label": "Shop Number",
                "fieldtype": "Data",
                "reqd": 1,
                "unique": 1
            },
            {
                "fieldname": "shop_name",
                "label": "Shop Name",
                "fieldtype": "Data",
                "reqd": 1
            },
            {
                "fieldname": "section_break_1",
                "label": "Shop Details",
                "fieldtype": "Section Break"
            },
            {
                "fieldname": "shop_floor",
                "label": "Shop Floor",
                "fieldtype": "Link",
                "options": "Shop Floor",
                "reqd": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "shop_type",
                "label": "Shop Type",
                "fieldtype": "Link",
                "options": "Shop Type",
                "reqd": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "column_break_2",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "area",
                "label": "Area",
                "fieldtype": "Float",
                "reqd": 1
            },
            {
                "fieldname": "monthly_rent",
                "label": "Monthly Rent",
                "fieldtype": "Currency",
                "reqd": 1
            },
            {
                "fieldname": "section_break_3",
                "label": "Occupancy",
                "fieldtype": "Section Break"
            },
            {
                "fieldname": "status",
                "label": "Status",
                "fieldtype": "Select",
                "options": "Available\nOccupied",
                "default": "Available",
                "reqd": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "column_break_4",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "tenant",
                "label": "Tenant",
                "fieldtype": "Link",
                "options": "Tenant",
                "read_only": 1
            }
        ],
        "permissions": [
            {
                "role": "System Manager",
                "read": 1,
                "write": 1,
                "create": 1,
                "delete": 1
            }
        ]
    })
    doc.insert(ignore_permissions=True)
    print("✓ Created Shop DocType")


def create_contract_doctype():
    """Create Contract DocType"""
    if frappe.db.exists("DocType", "Contract"):
        print("Contract already exists, skipping...")
        return

    doc = frappe.get_doc({
        "doctype": "DocType",
        "name": "Contract",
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
                "options": "Contract",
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
    print("✓ Created Contract DocType")


def create_rent_payment_doctype():
    """Create Rent Payment DocType"""
    if frappe.db.exists("DocType", "Rent Payment"):
        print("Rent Payment already exists, skipping...")
        return

    doc = frappe.get_doc({
        "doctype": "DocType",
        "name": "Rent Payment",
        "module": "Airport Shops",
        "autoname": "format:RP-{YYYY}-####",
        "naming_rule": "Expression",
        "fields": [
            {
                "fieldname": "section_break_1",
                "label": "Payment Details",
                "fieldtype": "Section Break"
            },
            {
                "fieldname": "contract",
                "label": "Contract",
                "fieldtype": "Link",
                "options": "Contract",
                "reqd": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "shop",
                "label": "Shop",
                "fieldtype": "Link",
                "options": "Shop",
                "fetch_from": "contract.shop",
                "read_only": 1
            },
            {
                "fieldname": "column_break_1",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "tenant",
                "label": "Tenant",
                "fieldtype": "Link",
                "options": "Tenant",
                "fetch_from": "contract.tenant",
                "read_only": 1
            },
            {
                "fieldname": "section_break_2",
                "label": "Payment Information",
                "fieldtype": "Section Break"
            },
            {
                "fieldname": "payment_month",
                "label": "Payment Month",
                "fieldtype": "Date",
                "reqd": 1,
                "in_list_view": 1,
                "description": "Which month is this payment for?"
            },
            {
                "fieldname": "payment_date",
                "label": "Payment Date",
                "fieldtype": "Date",
                "reqd": 1,
                "default": "Today"
            },
            {
                "fieldname": "column_break_3",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "amount",
                "label": "Amount",
                "fieldtype": "Currency",
                "reqd": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "section_break_4",
                "label": "Payment Method",
                "fieldtype": "Section Break"
            },
            {
                "fieldname": "payment_method",
                "label": "Payment Method",
                "fieldtype": "Select",
                "options": "Cash\nBank Transfer\nCheque\nCard",
                "reqd": 1
            },
            {
                "fieldname": "column_break_5",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "reference_number",
                "label": "Reference Number",
                "fieldtype": "Data"
            }
        ],
        "permissions": [
            {
                "role": "System Manager",
                "read": 1,
                "write": 1,
                "create": 1,
                "delete": 1
            }
        ]
    })
    doc.insert(ignore_permissions=True)
    print("✓ Created Rent Payment DocType")


def create_shop_lead_doctype():
    """Create Shop Lead DocType"""
    if frappe.db.exists("DocType", "Shop Lead"):
        print("Shop Lead already exists, skipping...")
        return

    doc = frappe.get_doc({
        "doctype": "DocType",
        "name": "Shop Lead",
        "module": "Airport Shops",
        "autoname": "format:LEAD-{YYYY}-####",
        "naming_rule": "Expression",
        "fields": [
            {
                "fieldname": "section_break_1",
                "label": "Lead Information",
                "fieldtype": "Section Break"
            },
            {
                "fieldname": "full_name",
                "label": "Full Name",
                "fieldtype": "Data",
                "reqd": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "email",
                "label": "Email",
                "fieldtype": "Data",
                "reqd": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "column_break_1",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "phone",
                "label": "Phone",
                "fieldtype": "Data",
                "reqd": 1
            },
            {
                "fieldname": "company_name",
                "label": "Company Name",
                "fieldtype": "Data"
            },
            {
                "fieldname": "section_break_2",
                "label": "Interest Details",
                "fieldtype": "Section Break"
            },
            {
                "fieldname": "interested_shop",
                "label": "Interested Shop",
                "fieldtype": "Link",
                "options": "Shop"
            },
            {
                "fieldname": "column_break_3",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "status",
                "label": "Status",
                "fieldtype": "Select",
                "options": "New\nContacted\nConverted\nRejected",
                "default": "New",
                "reqd": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "section_break_4",
                "fieldtype": "Section Break"
            },
            {
                "fieldname": "message",
                "label": "Message",
                "fieldtype": "Text"
            }
        ],
        "permissions": [
            {
                "role": "System Manager",
                "read": 1,
                "write": 1,
                "create": 1,
                "delete": 1
            },
            {
                "role": "Guest",
                "read": 1,
                "create": 1
            }
        ]
    })
    doc.insert(ignore_permissions=True)
    print("✓ Created Shop Lead DocType")


def create_airport_shop_settings_doctype():
    """Create Airport Shop Settings singleton DocType"""
    if frappe.db.exists("DocType", "Airport Shop Settings"):
        print("Airport Shop Settings already exists, skipping...")
        return

    doc = frappe.get_doc({
        "doctype": "DocType",
        "name": "Airport Shop Settings",
        "module": "Airport Shops",
        "issingle": 1,
        "fields": [
            {
                "fieldname": "section_break_1",
                "label": "Default Settings",
                "fieldtype": "Section Break"
            },
            {
                "fieldname": "default_rent_amount",
                "label": "Default Rent Amount",
                "fieldtype": "Currency",
                "default": "1000"
            },
            {
                "fieldname": "section_break_2",
                "label": "Reminder Settings",
                "fieldtype": "Section Break"
            },
            {
                "fieldname": "enable_rent_reminders",
                "label": "Enable Rent Reminders",
                "fieldtype": "Check",
                "default": "1"
            }
        ],
        "permissions": [
            {
                "role": "System Manager",
                "read": 1,
                "write": 1,
                "create": 1
            }
        ]
    })
    doc.insert(ignore_permissions=True)
    print("✓ Created Airport Shop Settings DocType")


def create_shop_type_fixtures():
    """Create Shop Type fixtures"""
    fixtures = ["Stall", "Walk-through", "Normal"]

    for fixture in fixtures:
        if not frappe.db.exists("Shop Type", fixture):
            doc = frappe.get_doc({
                "doctype": "Shop Type",
                "type_name": fixture,
                "enabled": 1
            })
            doc.insert(ignore_permissions=True)
            print(f"✓ Created Shop Type: {fixture}")
        else:
            print(f"Shop Type '{fixture}' already exists, skipping...")


def create_all_doctypes():
    """Main function to create all Day 4 DocTypes"""
    frappe.flags.in_install = True

    print("\n" + "="*60)
    print("CREATING DAY 4 DOCTYPES")
    print("="*60 + "\n")

    # Part 1: Flight Features
    print("\n--- Part 1: Flight Features ---")
    create_crew_member_doctype()
    update_airplane_flight_doctype()
    update_airplane_ticket_doctype()

    # Part 2: Airport Shops Module
    print("\n--- Part 2: Airport Shops Module ---")
    create_airport_shops_module()
    create_shop_type_doctype()
    create_shop_floor_doctype()
    create_tenant_doctype()
    create_shop_doctype()
    create_contract_doctype()
    create_rent_payment_doctype()
    create_shop_lead_doctype()
    create_airport_shop_settings_doctype()

    # Create fixtures
    print("\n--- Creating Fixtures ---")
    create_shop_type_fixtures()

    frappe.db.commit()

    print("\n" + "="*60)
    print("✓ ALL DOCTYPES CREATED SUCCESSFULLY!")
    print("="*60 + "\n")
    print("Next steps:")
    print("1. Run: bench --site airport.local export-fixtures")
    print("2. Run: bench --site airport.local clear-cache")
    print("3. Refresh your browser")
    print("")