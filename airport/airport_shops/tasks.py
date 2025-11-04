# Copyright (c) 2025, Unity and contributors
# For license information, please see license.txt

"""
Scheduled tasks for Airport Shops module
"""

import frappe
from frappe.utils import now_datetime, format_date


def send_monthly_rent_reminders():
	"""
	Send rent reminders for all active contracts
	Runs on the 1st of every month
	"""
	# Check if reminders are enabled in settings
	settings = frappe.get_single("Airport Shop Settings")

	if not settings.enable_rent_reminders:
		frappe.log("Rent reminders are disabled in settings")
		return

	# Get all active contracts
	active_contracts = frappe.get_all(
		"Rent Contract",
		filters={
			"status": "Active",
			"docstatus": 1  # Only submitted contracts
		},
		fields=["name", "shop", "tenant", "rent_amount"]
	)

	if not active_contracts:
		frappe.log("No active contracts found for rent reminders")
		return

	# Get current month in format YYYY-MM-01
	current_month = now_datetime().strftime("%Y-%m-01")

	sent_count = 0
	skipped_count = 0
	created_count = 0

	for contract in active_contracts:
		# Check if payment already exists for this month
		payment_exists = frappe.db.exists("Rent Payment", {
			"contract": contract.name,
			"payment_month": current_month,
			"docstatus": ["!=", 2]  # Exclude cancelled
		})

		if not payment_exists:
			# Create unpaid rent payment record
			try:
				payment = frappe.get_doc({
					"doctype": "Rent Payment",
					"contract": contract.name,
					"shop": contract.shop,
					"tenant": contract.tenant,
					"payment_month": current_month,
					"amount": contract.rent_amount,
					"payment_status": "Unpaid",
					"outstanding_amount": contract.rent_amount,
					"payment_method": "Bank Transfer"  # Default method
				})
				payment.insert(ignore_permissions=True)
				frappe.db.commit()
				created_count += 1
			except Exception as e:
				frappe.log_error(
					f"Failed to create payment record for contract {contract.name}: {str(e)}",
					"Rent Payment Creation Failed"
				)
				continue

		# Get tenant email
		tenant = frappe.get_doc("Tenant", contract.tenant)

		if not tenant.email:
			frappe.log_error(
				f"Tenant {contract.tenant} has no email address",
				"Rent Reminder Failed"
			)
			if not payment_exists:
				skipped_count += 1
			continue

		# Send reminder email only for unpaid payments
		# Get the payment record to check status
		payment_record = frappe.get_value("Rent Payment", {
			"contract": contract.name,
			"payment_month": current_month,
			"docstatus": ["!=", 2]
		}, ["name", "payment_status"], as_dict=True)

		if payment_record and payment_record.payment_status == "Unpaid":
			try:
				send_rent_reminder_email(
					tenant_email=tenant.email,
					tenant_name=tenant.tenant_name,
					shop_number=contract.shop,
					rent_amount=contract.rent_amount,
					month=format_date(current_month, "MMMM YYYY")
				)
				sent_count += 1
			except Exception as e:
				frappe.log_error(
					f"Failed to send reminder to {tenant.email}: {str(e)}",
					"Rent Reminder Failed"
				)
		else:
			# Already paid, skip sending reminder
			skipped_count += 1

	# Log summary
	frappe.log(
		f"Rent reminder completed: {created_count} payment records created, {sent_count} emails sent, {skipped_count} skipped (already paid)"
	)


def send_rent_reminder_email(tenant_email, tenant_name, shop_number, rent_amount, month):
	"""
	Send rent reminder email to tenant

	Args:
		tenant_email: Email address of tenant
		tenant_name: Name of tenant
		shop_number: Shop number
		rent_amount: Monthly rent amount
		month: Month name (e.g., "November 2025")
	"""
	subject = f"Rent Payment Reminder for {month}"

	message = f"""
	<p>Dear {tenant_name},</p>

	<p>This is a friendly reminder that your monthly rent payment for Shop <b>{shop_number}</b> is due.</p>

	<p><b>Details:</b></p>
	<ul>
		<li>Shop: {shop_number}</li>
		<li>Month: {month}</li>
		<li>Amount: {frappe.utils.fmt_money(rent_amount, currency=frappe.defaults.get_global_default('currency'))}</li>
	</ul>

	<p>Please make the payment at your earliest convenience.</p>

	<p>If you have already made the payment, please disregard this reminder.</p>

	<p>Thank you,<br>
	Airport Management</p>
	"""

	frappe.sendmail(
		recipients=[tenant_email],
		subject=subject,
		message=message,
		now=True
	)
