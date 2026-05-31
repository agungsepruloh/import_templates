from odoo.tests import tagged
from odoo.tests.common import TransactionCase


@tagged("post_install", "-at_install")
class TestImportPurchaseTemplate(TransactionCase):
    def test_get_import_templates(self):
        templates = self.env["purchase.order"].get_import_templates()

        self.assertEqual(
            templates,
            [
                {
                    "label": "Import Template for Purchase Orders",
                    "template": "import_purchase_template/static/xls/purchase_order_template.xlsx",
                }
            ],
        )

    def test_date_approve_is_writable(self):
        self.assertFalse(self.env["purchase.order"]._fields["date_approve"].readonly)
