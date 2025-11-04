# Copyright (c) 2025, Unity and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class RentPayment(Document):
	def validate(self):
		"""Validate rent payment before saving"""
		# Fetch shop and tenant from contract if not set
		if self.contract and not self.shop:
			contract = frappe.get_doc("Rent Contract", self.contract)
			self.shop = contract.shop
			self.tenant = contract.tenant

		# Ensure amount is positive
		if self.amount and self.amount <= 0:
			frappe.throw("Amount must be greater than 0")

		# Calculate outstanding amount based on payment status
		if self.payment_status == "Paid":
			self.outstanding_amount = 0
		else:
			# If unpaid, outstanding amount equals the total amount
			self.outstanding_amount = self.amount if self.amount else 0

		# Check for duplicate payment for the same contract and month
		if self.contract and self.payment_month:
			existing = frappe.db.exists("Rent Payment", {
				"contract": self.contract,
				"payment_month": self.payment_month,
				"name": ["!=", self.name],
				"docstatus": ["!=", 2]  # Exclude cancelled documents
			})

			if existing:
				frappe.throw(f"Payment already exists for {self.payment_month.strftime('%B %Y') if hasattr(self.payment_month, 'strftime') else self.payment_month}")

	def on_update(self):
		"""Update contract paid amount when payment status changes"""
		if self.has_value_changed("payment_status") and self.contract:
			old_status = self.get_doc_before_save().payment_status if self.get_doc_before_save() else None
			new_status = self.payment_status

			# Get the contract
			contract = frappe.get_doc("Rent Contract", self.contract)

			# If changing from Unpaid to Paid, add amount to contract
			if old_status != "Paid" and new_status == "Paid":
				contract.update_paid_amount(self.amount, operation="add")
				frappe.msgprint(f"Contract {self.contract} updated: Paid amount increased by {frappe.utils.fmt_money(self.amount)}")

			# If changing from Paid to Unpaid, subtract amount from contract
			elif old_status == "Paid" and new_status != "Paid":
				contract.update_paid_amount(self.amount, operation="subtract")
				frappe.msgprint(f"Contract {self.contract} updated: Paid amount decreased by {frappe.utils.fmt_money(self.amount)}")
