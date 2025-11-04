# Copyright (c) 2025, Unity and contributors
# For license information, please see license.txt

"""
Airport Shops API - Using Frappe's Default REST API

This module demonstrates that custom API methods are NOT needed when using Frappe.
Frappe automatically provides REST API endpoints for all DocTypes at:

    /api/resource/{DocType}

AVAILABLE ENDPOINTS (automatically provided by Frappe):

1. List all shops:
   GET /api/resource/Shop

2. Get specific shop:
   GET /api/resource/Shop/{shop_name}

3. Create shop:
   POST /api/resource/Shop

4. Update shop:
   PUT /api/resource/Shop/{shop_name}

5. Delete shop:
   DELETE /api/resource/Shop/{shop_name}

FEATURES:
- Automatic filtering, sorting, pagination
- Built-in permission checking
- Validation applied automatically
- Guest access controlled via DocType permissions
- No custom code required!

EXAMPLE USAGE:

# Get all available shops
GET /api/resource/Shop?filters=[["status","=","Available"]]

# Get shop with specific fields
GET /api/resource/Shop?fields=["name","shop_number","shop_name","status"]

# Create new shop
POST /api/resource/Shop
{
  "shop_number": "AS-999",
  "shop_name": "New Shop",
  "shop_location": "CCU Domestic Terminal Gate Area",
  "area": 120.0,
  "monthly_rent": 75000.0,
  "status": "Available"
}

# Create shop lead (public endpoint - guest access enabled)
POST /api/resource/Shop Lead
{
  "full_name": "Ravi Kumar",
  "email": "ravi@example.com",
  "phone": "+91-9876543210",
  "company_name": "Kumar Sweets",
  "interested_shop": "AS-101",
  "message": "Interested in leasing"
}

DOCUMENTATION:
- Frappe REST API: https://frappeframework.com/docs/user/en/api/rest
- Bruno API Collection: /apps/airport/bruno/Airport_Shops_API/
- See README.md in Bruno collection for complete examples

NOTE: This file is kept for documentation purposes. All API functionality
is provided by Frappe's default REST API system. No custom methods needed!
"""

import frappe

# No custom API methods needed - Frappe provides everything automatically!
# See the documentation above for usage examples.
