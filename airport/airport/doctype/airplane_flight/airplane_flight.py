# Copyright (c) 2025, Unity and contributors
# For license information, please see license.txt

import frappe
from frappe.website.website_generator import WebsiteGenerator
from frappe.utils import now_datetime


class AirplaneFlight(WebsiteGenerator):
	def validate(self):
		"""Validate crew assignments"""
		# Ensure at least one captain is assigned
		if self.crew_assignments:
			has_captain = any(crew.is_captain for crew in self.crew_assignments)
			if not has_captain:
				frappe.throw("At least one crew member must be designated as Captain")

	def on_update(self):
		"""Check if gate number changed and sync to tickets"""
		if self.has_value_changed("gate_number"):
			# Get the old gate number
			old_gate = self.get_doc_before_save().gate_number if self.get_doc_before_save() else None

			# Enqueue background job to sync gate number to all tickets
			frappe.enqueue(
				sync_gate_to_tickets,
				flight=self.name,
				new_gate=self.gate_number,
				old_gate=old_gate,
				queue='long',
				timeout=600,
				job_name=f'gate_sync_{self.name}'
			)

			frappe.msgprint(
				f"Gate number updated from {old_gate or 'None'} to {self.gate_number}. "
				f"Syncing to all tickets in background..."
			)

	def on_submit(self):
		"""Set status to Completed when flight is submitted"""
		self.status = "Completed"


def sync_gate_to_tickets(flight, new_gate, old_gate):
	"""
	Background job to sync gate number to all tickets for a flight

	Args:
		flight: Flight name/ID
		new_gate: New gate number
		old_gate: Old gate number (for logging)
	"""
	# Get all tickets for this flight
	tickets = frappe.get_all("Airplane Ticket",
							filters={"flight": flight},
							pluck="name")

	success_count = 0
	error_count = 0

	for ticket_name in tickets:
		try:
			ticket = frappe.get_doc("Airplane Ticket", ticket_name)
			ticket.gate_number = new_gate
			ticket.save(ignore_permissions=True)
			success_count += 1
		except Exception as e:
			frappe.log_error(f"Failed to update ticket {ticket_name}: {str(e)}")
			error_count += 1

	frappe.db.commit()

	# Log completion
	message = f"Gate sync completed for flight {flight}. Updated {success_count} tickets."
	if error_count > 0:
		message += f" {error_count} errors occurred."

	frappe.log(message)

	# Send notification to user who initiated the change
	frappe.publish_realtime(
		event="gate_sync_complete",
		message=message,
		user=frappe.session.user
	)
