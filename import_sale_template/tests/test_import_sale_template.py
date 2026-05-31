from odoo.tests import tagged
from odoo.tests.common import TransactionCase


@tagged("post_install", "-at_install")
class TestImportSaleTemplate(TransactionCase):
    def test_get_import_templates(self):
        templates = self.env["sale.order"].get_import_templates()

        self.assertEqual(
            templates,
            [
                {
                    "label": "Import Template for Sales Orders",
                    "template": "import_sale_template/static/xls/sale_order_template.xlsx",
                }
            ],
        )
