import frappe


def get_context(context):
	"""
	Get context for shops list page
	"""
	context.no_cache = 1

	# Get all shops
	shops = frappe.get_all(
		"Shop",
		fields=["name", "shop_number", "shop_name", "shop_type", "status", "area", "shop_location"],
		order_by="shop_number"
	)

	context.shops = shops
	context.title = "Airport Shops"

	return context
