# Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt

import frappe
from frappe.contacts.doctype.address.address import get_company_address

from erpnext import get_default_company


def get_letter_head_preview_context(_doc: frappe._dict) -> frappe._dict:
	"""Add ERPNext company details to the generic Letter Head preview document."""
	company = get_default_company() or frappe.db.get_value("Company", {}, "name", order_by="creation asc")
	if not company:
		return frappe._dict()

	context = frappe._dict(
		{
			"doctype": "Sales Invoice",
			"company": company,
			"billing_address": None,
		}
	)
	context.update(get_company_address(company))
	return context
