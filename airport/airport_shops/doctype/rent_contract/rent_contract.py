# Copyright (c) 2025, Unity and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import getdate
from dateutil.relativedelta import relativedelta


class RentContract(Document):
	def validate(self):
		"""Validate contract before saving"""
		# Ensure end_date is after start_date
		if self.start_date and self.end_date:
			if getdate(self.end_date) <= getdate(self.start_date):
				frappe.throw("End Date must be after Start Date")

		# Calculate total amount for the contract period
		if self.start_date and self.end_date and self.rent_amount:
			start = getdate(self.start_date)
			end = getdate(self.end_date)

			# Calculate number of months between dates
			delta = relativedelta(end, start)
			total_months = delta.years * 12 + delta.months + 1  # +1 to include both start and end month

			# Calculate total amount
			self.total_amount = self.rent_amount * total_months

		# Calculate outstanding amount
		if self.total_amount:
			if not self.paid_amount:
				self.paid_amount = 0
			self.outstanding_amount = self.total_amount - self.paid_amount

	def on_submit(self):
		"""Actions to perform when contract is submitted"""
		# Update shop status to Occupied
		shop = frappe.get_doc("Shop", self.shop)
		shop.status = "Occupied"
		shop.tenant = self.tenant
		shop.save(ignore_permissions=True)

		frappe.msgprint(f"Shop {self.shop} is now marked as Occupied")

	def on_cancel(self):
		"""Actions to perform when contract is cancelled"""
		# Update shop status to Available
		shop = frappe.get_doc("Shop", self.shop)
		shop.status = "Available"
		shop.tenant = None
		shop.save(ignore_permissions=True)

		frappe.msgprint(f"Shop {self.shop} is now marked as Available")

	def update_paid_amount(self, amount, operation="add"):
		"""
		Update the paid amount and recalculate outstanding amount

		Args:
			amount (float): Amount to add or subtract
			operation (str): "add" to add amount, "subtract" to subtract
		"""
		if not self.paid_amount:
			self.paid_amount = 0

		if operation == "add":
			self.paid_amount += amount
		elif operation == "subtract":
			self.paid_amount -= amount

		# Ensure paid amount doesn't go negative
		if self.paid_amount < 0:
			self.paid_amount = 0

		# Recalculate outstanding amount
		self.outstanding_amount = self.total_amount - self.paid_amount

		# Save the contract
		self.flags.ignore_validate_update_after_submit = True
		self.save(ignore_permissions=True)
		frappe.db.commit()
