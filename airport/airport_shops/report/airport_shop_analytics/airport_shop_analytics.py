# Copyright (c) 2025, Unity and contributors
# For license information, please see license.txt


import frappe



def execute(filters=None):
	columns = get_columns()
	data = get_data(filters)
	chart = get_chart_data(data)

	return columns, data, None, chart



def get_columns():
	return [
		{
			"fieldname": "airport",
			"label": frappe._("Airport"),
			"fieldtype": "Link",
			"options": "Airport",
			"width": 200
		},
		{
			"fieldname": "total_shops",
			"label": frappe._("Total Shops"),
			"fieldtype": "Int",
			"width": 100
		},
		{
			"fieldname": "occupied",
			"label": frappe._("Occupied"),
			"fieldtype": "Int",
			"width": 100
		},
		{
			"fieldname": "available",
			"label": frappe._("Available"),
			"fieldtype": "Int",
			"width": 100
		},
		{
			"fieldname": "occupancy_rate",
			"label": frappe._("Occupancy %"),
			"fieldtype": "Percent",
			"width": 120
		},
		{
			"fieldname": "total_area",
			"label": frappe._("Total Area (sqm)"),
			"fieldtype": "Float",
			"width": 150
		},
		{
			"fieldname": "total_rent",
			"label": frappe._("Total Monthly Rent"),
			"fieldtype": "Currency",
			"width": 150
		},
	]



def get_data(filters):
	# Get all shop locations grouped by airport
	shop_locations = frappe.get_all(
		"Shop Location",
		fields=["name", "airport", "location_name"]
	)

	# Group locations by airport
	airports_dict = {}
	for location in shop_locations:
		if location.airport not in airports_dict:
			airports_dict[location.airport] = []
		airports_dict[location.airport].append(location.name)

	result = []

	# For each airport, aggregate all shops across all its locations
	for airport, location_names in airports_dict.items():
		# Get all shops for all locations in this airport
		all_shops = []
		for location_name in location_names:
			shops = frappe.get_all(
				"Shop",
				filters={"shop_location": location_name},
				fields=["status", "area", "monthly_rent"]
			)
			all_shops.extend(shops)

		if not all_shops:
			continue

		total_shops = len(all_shops)
		occupied = len([s for s in all_shops if s.status == "Occupied"])
		available = len([s for s in all_shops if s.status == "Available"])
		occupancy_rate = (occupied / total_shops * 100) if total_shops > 0 else 0
		total_area = sum(s.area for s in all_shops)
		total_rent = sum(s.monthly_rent for s in all_shops)

		result.append({
			"airport": airport,
			"total_shops": total_shops,
			"occupied": occupied,
			"available": available,
			"occupancy_rate": occupancy_rate,
			"total_area": total_area,
			"total_rent": total_rent,
		})

	return result



def get_chart_data(data):
	# Create a chart showing occupancy by airport
	labels = [d.get("airport") for d in data]
	occupied = [d.get("occupied") for d in data]
	available = [d.get("available") for d in data]

	return {
		"data": {
			"labels": labels,
			"datasets": [
				{
					"name": "Occupied",
					"values": occupied
				},
				{
					"name": "Available",
					"values": available
				}
			]
		},
		"type": "bar",
		"colors": ["#ef4444", "#10b981"]  # red for occupied, green for available
	}
