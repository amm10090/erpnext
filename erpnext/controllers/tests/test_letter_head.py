# Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt

from unittest.mock import patch

import frappe
from frappe.tests import IntegrationTestCase

from erpnext.controllers.letter_head import get_letter_head_preview_context


class TestLetterHeadPreview(IntegrationTestCase):
	@patch("erpnext.controllers.letter_head.get_company_address")
	@patch("erpnext.controllers.letter_head.get_default_company")
	def test_adds_erpnext_company_context(self, get_default_company, get_company_address):
		get_default_company.return_value = "Test Company"
		get_company_address.return_value = frappe._dict(
			company_address="Test Company-Billing", company_address_display="Test Address"
		)

		context = get_letter_head_preview_context(frappe._dict(doctype="Document"))

		self.assertEqual(context.doctype, "Sales Invoice")
		self.assertEqual(context.company, "Test Company")
		self.assertEqual(context.company_address, "Test Company-Billing")
		self.assertEqual(context.company_address_display, "Test Address")
