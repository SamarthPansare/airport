# Copyright (c) 2025, Unity and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import getdate, formatdate



def execute(filters=None):
	columns = get_columns()
	data = get_data(filters)

	return columns, data



def get_columns():
	return [
		{
			"fieldname": "payment_name",
			"label": _("Payment ID"),
			"fieldtype": "Link",
			"options": "Rent Payment",
			"width": 150
		},
		{
			"fieldname": "payment_month",
			"label": _("Payment Month"),
			"fieldtype": "Date",
			"width": 120
		},
		{
			"fieldname": "shop",
			"label": _("Shop"),
			"fieldtype": "Link",
			"options": "Shop",
			"width": 100
		},
		{
			"fieldname": "tenant",
			"label": _("Tenant"),
			"fieldtype": "Link",
			"options": "Tenant",
			"width": 150
		},
		{
			"fieldname": "tenant_name",
			"label": _("Tenant Name"),
			"fieldtype": "Data",
			"width": 180
		},
		{
			"fieldname": "amount",
			"label": _("Amount"),
			"fieldtype": "Currency",
			"width": 120
		},
		{
			"fieldname": "payment_date",
			"label": _("Payment Date"),
			"fieldtype": "Date",
			"width": 120
		},
		{
			"fieldname": "payment_method",
			"label": _("Method"),
			"fieldtype": "Data",
			"width": 100
		},
		{
			"fieldname": "status",
			"label": _("Status"),
			"fieldtype": "Data",
			"width": 100
		},
	]



def get_data(filters):
	# Build filter conditions
	conditions = []
	if filters and filters.get("from_date"):
		conditions.append(f"rp.payment_month >= '{filters.get('from_date')}'")
	if filters and filters.get("to_date"):
		conditions.append(f"rp.payment_month <= '{filters.get('to_date')}'")
	if filters and filters.get("tenant"):
		conditions.append(f"rp.tenant = '{filters.get('tenant')}'")
	if filters and filters.get("shop"):
		conditions.append(f"rp.shop = '{filters.get('shop')}'")

	where_clause = " AND " + " AND ".join(conditions) if conditions else ""

	# Query payment data with tenant information
	query = f"""
		SELECT
			rp.name as payment_name,
			rp.payment_month,
			rp.shop,
			rp.tenant,
			t.tenant_name,
			rp.amount,
			rp.payment_date,
			rp.payment_method,
			CASE
				WHEN rp.docstatus = 0 THEN 'Draft'
				WHEN rp.docstatus = 1 THEN 'Submitted'
				WHEN rp.docstatus = 2 THEN 'Cancelled'
			END as status
		FROM
			`tabRent Payment` rp
		LEFT JOIN
			`tabTenant` t ON rp.tenant = t.name
		WHERE
			rp.docstatus != 2
			{where_clause}
		ORDER BY
			rp.payment_month DESC, rp.payment_date DESC
	"""

	return frappe.db.sql(query, as_dict=1)
