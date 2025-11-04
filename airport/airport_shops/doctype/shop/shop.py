# Copyright (c) 2025, Unity and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Shop(Document):
	def validate(self):
		"""Validate shop before saving"""
		# Set default rent amount from settings if not provided
		if not self.monthly_rent:
			settings = frappe.get_single("Airport Shop Settings")
			if settings.default_rent_amount:
				self.monthly_rent = settings.default_rent_amount
				frappe.msgprint(f"Monthly Rent set to default amount: {frappe.utils.fmt_money(self.monthly_rent)}")
			else:
				frappe.throw("Monthly Rent is required. Please set a value or configure Default Rent Amount in Airport Shop Settings.")

		# Ensure area is positive
		if self.area and self.area <= 0:
			frappe.throw("Area must be greater than 0")

		# Ensure monthly rent is positive
		if self.monthly_rent and self.monthly_rent <= 0:
			frappe.throw("Monthly Rent must be greater than 0")

		# Validate status and tenant relationship
		if self.status == "Occupied" and not self.tenant:
			frappe.throw("Occupied shop must have a tenant assigned")

		if self.status == "Available" and self.tenant:
			frappe.throw("Available shop cannot have a tenant assigned")
