# Copyright (c) 2025, Unity and contributors
# For license information, please see license.txt

"""
Sample data for Airport Management System with unique Indian context
Run: bench --site airport.local execute airport.fixtures.sample_data.create_all_sample_data
"""

import frappe
from frappe.utils import today, add_months, add_days, getdate
import random


def create_all_sample_data():
	"""Create comprehensive sample data with unique Indian context"""
	frappe.flags.in_install = True

	print("\n" + "="*60)
	print("CREATING UNIQUE SAMPLE DATA (INDIAN CONTEXT)")
	print("="*60 + "\n")

	# Create data
	create_airports()
	create_airlines()
	create_airplanes()
	create_passengers()
	create_flights_with_crew()
	create_tickets()

	# Airport Shops data
	create_shop_locations()
	create_tenants()
	create_shops()
	create_rent_contracts()
	create_rent_payments()
	create_shop_leads()

	frappe.db.commit()

	print("\n" + "="*60)
	print("✓ ALL UNIQUE SAMPLE DATA CREATED SUCCESSFULLY!")
	print("="*60 + "\n")


def create_airports():
	"""Create diverse Indian airports"""
	airports = [
		{"code": "CCU", "city": "Kolkata", "country": "India"},
		{"code": "AMD", "city": "Ahmedabad", "country": "India"},
		{"code": "COK", "city": "Kochi", "country": "India"},
		{"code": "PNQ", "city": "Pune", "country": "India"},
		{"code": "GOI", "city": "Goa", "country": "India"},
	]

	for airport_data in airports:
		code = airport_data["code"]
		if not frappe.db.exists("Airport", code):
			airport = frappe.get_doc({
				"doctype": "Airport",
				"__newname": code,
				**airport_data
			})
			airport.insert(ignore_permissions=True)
			print(f"✓ Created Airport: {code}")


def create_airlines():
	"""Create diverse Indian airlines"""
	airlines = [
		{
			"name": "Alliance Air",
			"headquarters": "New Delhi, India",
			"customer_care_number": "+91-1860-233-1407",
			"founding_year": 1996
		},
		{
			"name": "Go First",
			"headquarters": "Mumbai, Maharashtra, India",
			"customer_care_number": "+91-9223-902020",
			"founding_year": 2005
		},
		{
			"name": "Star Air",
			"headquarters": "Bengaluru, Karnataka, India",
			"customer_care_number": "+91-9108-996699",
			"founding_year": 2019
		},
		{
			"name": "Air Asia India",
			"headquarters": "Bengaluru, Karnataka, India",
			"customer_care_number": "+91-8069-100300",
			"founding_year": 2014
		},
		{
			"name": "TruJet",
			"headquarters": "Hyderabad, Telangana, India",
			"customer_care_number": "+91-9849-012345",
			"founding_year": 2015
		},
	]

	for airline_data in airlines:
		if not frappe.db.exists("Airline", airline_data["name"]):
			airline = frappe.get_doc({
				"doctype": "Airline",
				**airline_data
			})
			airline.insert(ignore_permissions=True)
			print(f"✓ Created Airline: {airline_data['name']}")


def create_airplanes():
	"""Create airplanes for airlines"""
	airplanes = [
		{"model": "ATR 42-600", "capacity": 48, "airline": "Alliance Air"},
		{"model": "Airbus A320neo", "capacity": 186, "airline": "Go First"},
		{"model": "Embraer E175", "capacity": 78, "airline": "Star Air"},
		{"model": "Airbus A320", "capacity": 180, "airline": "Air Asia India"},
		{"model": "ATR 72-500", "capacity": 70, "airline": "TruJet"},
		{"model": "Boeing 737-800", "capacity": 189, "airline": "Go First"},
	]

	for plane_data in airplanes:
		existing = frappe.get_all("Airplane", filters={"model": plane_data["model"], "airline": plane_data["airline"]})
		if not existing:
			plane = frappe.get_doc({
				"doctype": "Airplane",
				**plane_data
			})
			plane.insert(ignore_permissions=True)
			print(f"✓ Created Airplane: {plane.name} ({plane_data['model']})")


def create_passengers():
	"""Create passengers with unique Indian names"""
	passengers = [
		{"first_name": "Aakash", "last_name": "Verma", "date_of_birth": "1991-02-14"},
		{"first_name": "Nisha", "last_name": "Banerjee", "date_of_birth": "1986-09-28"},
		{"first_name": "Varun", "last_name": "Chatterjee", "date_of_birth": "1993-06-19"},
		{"first_name": "Tanvi", "last_name": "Joshi", "date_of_birth": "1989-11-03"},
		{"first_name": "Rishi", "last_name": "Malhotra", "date_of_birth": "1994-04-25"},
		{"first_name": "Aditi", "last_name": "Pillai", "date_of_birth": "1988-08-17"},
		{"first_name": "Harish", "last_name": "Rao", "date_of_birth": "1992-01-09"},
		{"first_name": "Pooja", "last_name": "Saxena", "date_of_birth": "1990-12-21"},
		{"first_name": "Kishore", "last_name": "Bhat", "date_of_birth": "1987-07-15"},
		{"first_name": "Swati", "last_name": "Khanna", "date_of_birth": "1995-03-30"},
	]

	for passenger_data in passengers:
		full_name = f"{passenger_data['first_name']} {passenger_data['last_name']}"
		if not frappe.db.exists("Flight Passenger", full_name):
			passenger = frappe.get_doc({
				"doctype": "Flight Passenger",
				**passenger_data
			})
			passenger.insert(ignore_permissions=True)
			print(f"✓ Created Passenger: {full_name}")


def create_flights_with_crew():
	"""Create flights between Indian cities with crew"""
	airplanes = frappe.get_all("Airplane", fields=["name", "airline"], order_by="creation asc")
	airplane_map = {plane["airline"]: plane["name"] for plane in airplanes}

	flights = [
		{
			"airline": "Alliance Air",
			"source_airport": "CCU",
			"destination_airport": "GOI",
			"date_of_departure": today(),
			"time_of_departure": "07:15:00",
			"duration": 10800,  # 3 hours
			"flight_price": 4800.00,
			"gate_number": "A18",
			"crew": [
				{"crew_name": "Captain Abhishek Jain", "role": "Pilot", "is_captain": 1},
				{"crew_name": "First Officer Ritika Mehta", "role": "Co-Pilot", "is_captain": 0},
				{"crew_name": "Flight Attendant Sonal Kapoor", "role": "Flight Attendant", "is_captain": 0},
			]
		},
		{
			"airline": "Go First",
			"source_airport": "AMD",
			"destination_airport": "PNQ",
			"date_of_departure": today(),
			"time_of_departure": "11:00:00",
			"duration": 3600,  # 1 hour
			"flight_price": 3200.00,
			"gate_number": "B12",
			"crew": [
				{"crew_name": "Captain Manish Tiwari", "role": "Pilot", "is_captain": 1},
				{"crew_name": "First Officer Snehal Desai", "role": "Co-Pilot", "is_captain": 0},
				{"crew_name": "Flight Attendant Kunal Shetty", "role": "Flight Attendant", "is_captain": 0},
			]
		},
		{
			"airline": "Star Air",
			"source_airport": "COK",
			"destination_airport": "CCU",
			"date_of_departure": add_days(today(), 1),
			"time_of_departure": "13:45:00",
			"duration": 12600,  # 3.5 hours
			"flight_price": 5900.00,
			"gate_number": "C08",
			"crew": [
				{"crew_name": "Captain Prakash Nambiar", "role": "Pilot", "is_captain": 1},
				{"crew_name": "First Officer Gayatri Menon", "role": "Co-Pilot", "is_captain": 0},
				{"crew_name": "Flight Attendant Arjun Krishnan", "role": "Flight Attendant", "is_captain": 0},
			]
		},
		{
			"airline": "Air Asia India",
			"source_airport": "PNQ",
			"destination_airport": "AMD",
			"date_of_departure": add_days(today(), 1),
			"time_of_departure": "16:30:00",
			"duration": 3900,  # 1 hour 5 min
			"flight_price": 2800.00,
			"gate_number": "D05",
			"crew": [
				{"crew_name": "Captain Siddharth Mallik", "role": "Pilot", "is_captain": 1},
				{"crew_name": "First Officer Pallavi Shah", "role": "Co-Pilot", "is_captain": 0},
				{"crew_name": "Flight Attendant Nikhil Pandey", "role": "Flight Attendant", "is_captain": 0},
			]
		},
		{
			"airline": "TruJet",
			"source_airport": "GOI",
			"destination_airport": "COK",
			"date_of_departure": add_days(today(), 2),
			"time_of_departure": "19:00:00",
			"duration": 4500,  # 1 hour 15 min
			"flight_price": 3600.00,
			"gate_number": "E11",
			"crew": [
				{"crew_name": "Captain Dinesh Yadav", "role": "Pilot", "is_captain": 1},
				{"crew_name": "First Officer Lakshmi Iyer", "role": "Co-Pilot", "is_captain": 0},
				{"crew_name": "Flight Attendant Manoj Pillai", "role": "Flight Attendant", "is_captain": 0},
			]
		},
	]

	for flight_data in flights:
		crew_list = flight_data.pop("crew")
		airline = flight_data.pop("airline")

		flight_data["airplane"] = airplane_map.get(airline)

		if not flight_data["airplane"]:
			print(f"⚠ Skipping flight - airplane not found for {airline}")
			continue

		flight = frappe.get_doc({
			"doctype": "Airplane Flight",
			"status": "Scheduled",
			**flight_data
		})

		for crew_member in crew_list:
			flight.append("crew_assignments", crew_member)

		flight.insert(ignore_permissions=True)
		print(f"✓ Created Flight: {flight.name} with {len(crew_list)} crew members")


def create_tickets():
	"""Create airplane tickets"""
	flights = frappe.get_all("Airplane Flight", filters={"docstatus": 0}, pluck="name")
	passengers = frappe.get_all("Flight Passenger", pluck="name")

	if not flights or not passengers:
		print("⚠ No flights or passengers found, skipping tickets")
		return

	for i, flight_name in enumerate(flights):
		flight = frappe.get_doc("Airplane Flight", flight_name)
		passenger = passengers[i % len(passengers)]

		ticket = frappe.get_doc({
			"doctype": "Airplane Ticket",
			"passenger": passenger,
			"flight": flight_name,
			"seat": f"{random.randint(1, 25)}{random.choice(['A', 'B', 'C', 'D', 'E', 'F'])}",
			"flight_price": random.choice([2800, 3200, 4800, 5900]),
			"status": "Booked"
		})
		ticket.insert(ignore_permissions=True)
		print(f"✓ Created Ticket: {ticket.name}")


def create_shop_locations():
	"""Create shop locations at different Indian airports"""
	shop_locations = [
		{"location_name": "CCU Domestic Terminal Gate Area", "airport": "CCU", "description": "Domestic terminal shopping zone"},
		{"location_name": "CCU International Departures Duty Free", "airport": "CCU", "description": "International departures area"},
		{"location_name": "AMD Terminal 1 Food Plaza", "airport": "AMD", "description": "Main food court and retail"},
		{"location_name": "AMD Terminal 1 Arrivals Hall", "airport": "AMD", "description": "Arrivals shopping corridor"},
		{"location_name": "COK International Departures", "airport": "COK", "description": "International departures retail zone"},
		{"location_name": "COK Domestic Arrivals", "airport": "COK", "description": "Domestic arrivals retail area"},
		{"location_name": "PNQ Departure Lounge Level 2", "airport": "PNQ", "description": "Upper level departure shopping"},
		{"location_name": "PNQ Main Concourse", "airport": "PNQ", "description": "Central retail corridor"},
		{"location_name": "GOI Arrivals Plaza", "airport": "GOI", "description": "Arrivals shopping area"},
		{"location_name": "GOI Departures Retail Zone", "airport": "GOI", "description": "Departures level shopping"},
	]

	for location_data in shop_locations:
		if not frappe.db.exists("Shop Location", location_data["location_name"]):
			location = frappe.get_doc({
				"doctype": "Shop Location",
				**location_data
			})
			location.insert(ignore_permissions=True)
			print(f"✓ Created Shop Location: {location_data['location_name']}")


def create_tenants():
	"""Create tenants with unique Indian businesses"""
	tenants = [
		{
			"tenant_name": "Amul Ice Cream Parlour",
			"company_name": "Gujarat Cooperative Milk Marketing Federation",
			"contact_person": "Ramesh Patel",
			"email": "ramesh@amul.coop",
			"phone_number": "+91-9825671234",
			"address": "Anand, Gujarat"
		},
		{
			"tenant_name": "Reliance Digital Express",
			"company_name": "Reliance Retail Ltd.",
			"contact_person": "Suresh Ambani",
			"email": "suresh@reliancedigital.in",
			"phone_number": "+91-9876512340",
			"address": "Navi Mumbai, Maharashtra"
		},
		{
			"tenant_name": "Big Bazaar General Store",
			"company_name": "Future Retail Limited",
			"contact_person": "Kavita Biyani",
			"email": "kavita@bigbazaar.com",
			"phone_number": "+91-9823456712",
			"address": "Mumbai, Maharashtra"
		},
		{
			"tenant_name": "Titan Eye Plus",
			"company_name": "Titan Company Limited",
			"contact_person": "Naresh Kumar",
			"email": "naresh@titaneyeplus.in",
			"phone_number": "+91-9945678123",
			"address": "Hosur, Tamil Nadu"
		},
		{
			"tenant_name": "Peter England Store",
			"company_name": "Aditya Birla Fashion Retail Ltd.",
			"contact_person": "Mohan Birla",
			"email": "mohan@peterengland.com",
			"phone_number": "+91-9867891234",
			"address": "Bengaluru, Karnataka"
		},
		{
			"tenant_name": "Manyavar Ethnic Wear",
			"company_name": "Vedant Fashions Ltd.",
			"contact_person": "Ravi Modi",
			"email": "ravi@manyavar.com",
			"phone_number": "+91-9834512678",
			"address": "Kolkata, West Bengal"
		},
		{
			"tenant_name": "Patanjali Ayurved Store",
			"company_name": "Patanjali Ayurved Limited",
			"contact_person": "Balkrishna Acharya",
			"email": "balkrishna@patanjali.com",
			"phone_number": "+91-9856712345",
			"address": "Haridwar, Uttarakhand"
		},
		{
			"tenant_name": "Bata Shoe Shop",
			"company_name": "Bata India Limited",
			"contact_person": "Ashish Bata",
			"email": "ashish@bata.in",
			"phone_number": "+91-9823467890",
			"address": "Bengaluru, Karnataka"
		},
		{
			"tenant_name": "McDonald's India",
			"company_name": "Westlife Development Limited",
			"contact_person": "Amit Jatia",
			"email": "amit@mcdonalds.in",
			"phone_number": "+91-9812345678",
			"address": "Mumbai, Maharashtra"
		},
		{
			"tenant_name": "FabIndia Handicrafts",
			"company_name": "Fabindia Overseas Pvt Ltd.",
			"contact_person": "Sunil Chainani",
			"email": "sunil@fabindia.com",
			"phone_number": "+91-9867123456",
			"address": "New Delhi"
		},
	]

	for tenant_data in tenants:
		if not frappe.db.exists("Tenant", tenant_data["tenant_name"]):
			tenant = frappe.get_doc({
				"doctype": "Tenant",
				**tenant_data
			})
			tenant.insert(ignore_permissions=True)
			print(f"✓ Created Tenant: {tenant_data['tenant_name']}")


def create_shops():
	"""Create shops in various locations with unique INR pricing"""
	shop_types = frappe.get_all("Shop Type", filters={"enabled": 1}, pluck="name")
	shop_locations = frappe.get_all("Shop Location", pluck="name")

	if not shop_types or not shop_locations:
		print("⚠ No shop types or locations found, skipping shops")
		return

	shops = [
		{"shop_number": "AS-101", "shop_name": "Ice Cream Delight", "shop_location": shop_locations[0], "shop_type": shop_types[0] if len(shop_types) > 0 else None, "area": 32.5, "monthly_rent": 52000, "status": "Available"},
		{"shop_number": "AS-102", "shop_name": "Digital Hub", "shop_location": shop_locations[0], "shop_type": shop_types[2] if len(shop_types) > 2 else None, "area": 48.0, "monthly_rent": 128000, "status": "Available"},
		{"shop_number": "AS-103", "shop_name": "Quick Mart", "shop_location": shop_locations[1], "shop_type": shop_types[1] if len(shop_types) > 1 else None, "area": 55.0, "monthly_rent": 167000, "status": "Available"},
		{"shop_number": "AS-104", "shop_name": "Vision Care Center", "shop_location": shop_locations[1], "shop_type": shop_types[2] if len(shop_types) > 2 else None, "area": 28.0, "monthly_rent": 87000, "status": "Available"},
		{"shop_number": "AS-105", "shop_name": "Fashion Point", "shop_location": shop_locations[2], "shop_type": shop_types[2] if len(shop_types) > 2 else None, "area": 62.0, "monthly_rent": 195000, "status": "Available"},
		{"shop_number": "AS-106", "shop_name": "Ethnic Corner", "shop_location": shop_locations[2], "shop_type": shop_types[2] if len(shop_types) > 2 else None, "area": 45.0, "monthly_rent": 142000, "status": "Available"},
		{"shop_number": "AS-107", "shop_name": "Wellness Junction", "shop_location": shop_locations[3], "shop_type": shop_types[1] if len(shop_types) > 1 else None, "area": 38.0, "monthly_rent": 103000, "status": "Available"},
		{"shop_number": "AS-108", "shop_name": "Footwear Gallery", "shop_location": shop_locations[3], "shop_type": shop_types[2] if len(shop_types) > 2 else None, "area": 42.0, "monthly_rent": 118000, "status": "Available"},
		{"shop_number": "AS-109", "shop_name": "Quick Eats Plaza", "shop_location": shop_locations[4], "shop_type": shop_types[0] if len(shop_types) > 0 else None, "area": 58.0, "monthly_rent": 215000, "status": "Available"},
		{"shop_number": "AS-110", "shop_name": "Souvenir Spot", "shop_location": shop_locations[4], "shop_type": shop_types[1] if len(shop_types) > 1 else None, "area": 35.0, "monthly_rent": 96000, "status": "Available"},
		{"shop_number": "AS-111", "shop_name": "Coffee Delight", "shop_location": shop_locations[5], "shop_type": shop_types[0] if len(shop_types) > 0 else None, "area": 26.0, "monthly_rent": 63000, "status": "Available"},
		{"shop_number": "AS-112", "shop_name": "Book Paradise", "shop_location": shop_locations[5], "shop_type": shop_types[1] if len(shop_types) > 1 else None, "area": 44.0, "monthly_rent": 124000, "status": "Available"},
		{"shop_number": "AS-113", "shop_name": "Travel Essentials Hub", "shop_location": shop_locations[6], "shop_type": shop_types[2] if len(shop_types) > 2 else None, "area": 39.0, "monthly_rent": 112000, "status": "Available"},
		{"shop_number": "AS-114", "shop_name": "Snack Station", "shop_location": shop_locations[7], "shop_type": shop_types[0] if len(shop_types) > 0 else None, "area": 22.0, "monthly_rent": 48000, "status": "Available"},
		{"shop_number": "AS-115", "shop_name": "Gift Emporium", "shop_location": shop_locations[8], "shop_type": shop_types[1] if len(shop_types) > 1 else None, "area": 31.0, "monthly_rent": 78000, "status": "Available"},
	]

	for shop_data in shops:
		if not frappe.db.exists("Shop", shop_data["shop_number"]):
			shop = frappe.get_doc({
				"doctype": "Shop",
				**shop_data
			})
			shop.insert(ignore_permissions=True)
			print(f"✓ Created Shop: {shop_data['shop_number']}")


def create_rent_contracts():
	"""Create rent contracts with unique INR amounts and varied contract periods"""
	tenants = frappe.get_all("Tenant", pluck="name", limit=6)
	shops = frappe.get_all("Shop", filters={"status": "Available"}, pluck="name", limit=6)

	if not tenants or not shops:
		print("⚠ No tenants or available shops found, skipping contracts")
		return

	# Different contract periods for each contract
	contract_periods = [
		{"start_months_ago": -6, "end_months_ahead": 6},   # 12-month contract (started 6 months ago)
		{"start_months_ago": -3, "end_months_ahead": 9},   # 12-month contract (started 3 months ago)
		{"start_months_ago": -4, "end_months_ahead": 14},  # 18-month contract (started 4 months ago)
		{"start_months_ago": -2, "end_months_ahead": 10},  # 12-month contract (started 2 months ago)
		{"start_months_ago": -5, "end_months_ahead": 19},  # 24-month contract (started 5 months ago)
		{"start_months_ago": -1, "end_months_ahead": 5},   # 6-month contract (started 1 month ago)
	]

	for i, (tenant, shop) in enumerate(zip(tenants, shops)):
		shop_doc = frappe.get_doc("Shop", shop)
		period = contract_periods[i] if i < len(contract_periods) else contract_periods[0]

		contract = frappe.get_doc({
			"doctype": "Rent Contract",
			"shop": shop,
			"tenant": tenant,
			"start_date": add_months(today(), period["start_months_ago"]),
			"end_date": add_months(today(), period["end_months_ahead"]),
			"status": "Active",
			"security_deposit": shop_doc.monthly_rent * 3  # 3 months rent as security
		})
		contract.insert(ignore_permissions=True)
		contract.submit()
		print(f"✓ Created and submitted Rent Contract: {contract.name} (Period: {period['start_months_ago']} to +{period['end_months_ahead']} months)")


def create_rent_payments():
	"""Create rent payments with Indian payment methods"""
	contracts = frappe.get_all("Rent Contract", filters={"docstatus": 1, "status": "Active"}, pluck="name")

	if not contracts:
		print("⚠ No active contracts found, skipping payments")
		return

	payment_methods = ["Cash", "Bank Transfer", "Cheque", "Card"]

	for contract_name in contracts:
		contract = frappe.get_doc("Rent Contract", contract_name)

		# Payment for 4 months ago
		month1 = getdate(add_months(today(), -4)).replace(day=1)
		if not frappe.db.exists("Rent Payment", {"contract": contract_name, "payment_month": month1}):
			payment1 = frappe.get_doc({
				"doctype": "Rent Payment",
				"contract": contract_name,
				"payment_month": month1,
				"payment_date": add_months(today(), -4),
				"amount": contract.rent_amount,
				"payment_status": "Paid",
				"outstanding_amount": 0,
				"payment_method": random.choice(payment_methods),
				"reference_number": f"PAY{random.randint(100000, 999999)}"
			})
			payment1.insert(ignore_permissions=True)
			print(f"✓ Created Rent Payment: {payment1.name}")

		# Payment for 3 months ago
		month2 = getdate(add_months(today(), -3)).replace(day=1)
		if not frappe.db.exists("Rent Payment", {"contract": contract_name, "payment_month": month2}):
			payment2 = frappe.get_doc({
				"doctype": "Rent Payment",
				"contract": contract_name,
				"payment_month": month2,
				"payment_date": add_months(today(), -3),
				"amount": contract.rent_amount,
				"payment_status": "Paid",
				"outstanding_amount": 0,
				"payment_method": random.choice(payment_methods),
				"reference_number": f"PAY{random.randint(100000, 999999)}"
			})
			payment2.insert(ignore_permissions=True)
			print(f"✓ Created Rent Payment: {payment2.name}")

		# Payment for 2 months ago
		month3 = getdate(add_months(today(), -2)).replace(day=1)
		if random.choice([True, True, False]) and not frappe.db.exists("Rent Payment", {"contract": contract_name, "payment_month": month3}):
			payment3 = frappe.get_doc({
				"doctype": "Rent Payment",
				"contract": contract_name,
				"payment_month": month3,
				"payment_date": add_months(today(), -2),
				"amount": contract.rent_amount,
				"payment_status": "Paid",
				"outstanding_amount": 0,
				"payment_method": random.choice(payment_methods),
				"reference_number": f"PAY{random.randint(100000, 999999)}"
			})
			payment3.insert(ignore_permissions=True)
			print(f"✓ Created Rent Payment: {payment3.name}")


def create_shop_leads():
	"""Create shop leads with unique Indian context"""
	shops = frappe.get_all("Shop", filters={"status": "Available"}, pluck="name", limit=6)

	if not shops:
		print("⚠ No available shops found, skipping leads")
		return

	leads = [
		{
			"full_name": "Rajan Mehta",
			"email": "rajan@example.com",
			"phone": "+91-9234567812",
			"company_name": "Mehta Sweets & Snacks",
			"interested_shop": shops[0] if len(shops) > 0 else None,
			"message": "Looking for space to open traditional sweet shop",
			"status": "New"
		},
		{
			"full_name": "Deepa Kulkarni",
			"email": "deepa@example.com",
			"phone": "+91-9345678923",
			"company_name": "Saree Palace",
			"interested_shop": shops[1] if len(shops) > 1 else None,
			"message": "Interested in retail space for designer sarees and ethnic wear",
			"status": "Contacted"
		},
		{
			"full_name": "Venkat Rao",
			"email": "venkat@example.com",
			"phone": "+91-9456789034",
			"company_name": "South Indian Filter Coffee",
			"interested_shop": shops[2] if len(shops) > 2 else None,
			"message": "Want to set up authentic South Indian coffee kiosk",
			"status": "New"
		},
		{
			"full_name": "Seema Aggarwal",
			"email": "seema@example.com",
			"phone": "+91-9567890145",
			"company_name": "Aggarwal Jewelers",
			"interested_shop": shops[3] if len(shops) > 3 else None,
			"message": "Looking for premium retail space for gold and diamond jewelry",
			"status": "Converted"
		},
		{
			"full_name": "Tarun Bose",
			"email": "tarun@example.com",
			"phone": "+91-9678901256",
			"company_name": "Bengal Handicrafts",
			"interested_shop": shops[4] if len(shops) > 4 else None,
			"message": "Need space to showcase traditional Bengali handicrafts",
			"status": "Contacted"
		},
		{
			"full_name": "Anjana Nair",
			"email": "anjana@example.com",
			"phone": "+91-9789012367",
			"company_name": "Kerala Spices Export",
			"interested_shop": shops[5] if len(shops) > 5 else None,
			"message": "Looking for retail outlet for authentic Kerala spices and products",
			"status": "New"
		},
	]

	for lead_data in leads:
		if lead_data["interested_shop"]:
			lead = frappe.get_doc({
				"doctype": "Shop Lead",
				**lead_data
			})
			lead.insert(ignore_permissions=True)
			print(f"✓ Created Shop Lead: {lead.name}")
