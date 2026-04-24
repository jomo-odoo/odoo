from odoo.tests.common import TransactionCase

class TestCustomSalesInvoice(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.partner = cls.env['res.partner'].create({
            'name': 'Test Customer',
        })
        # Try to get or create an income account for testing
        cls.income_account = cls.env['account.account'].search([('account_type', '=', 'income')], limit=1)
        if not cls.income_account:
            cls.income_account = cls.env['account.account'].create({
                'name': 'Test Income',
                'code': '400000',
                'account_type': 'income',
            })
            
        cls.product = cls.env['product.product'].create({
            'name': 'Test Product',
            'list_price': 100.0,
            'property_account_income_id': cls.income_account.id,
        })
        
    def test_invoice_rendering(self):
        # Create an invoice
        invoice = self.env['account.move'].create({
            'move_type': 'out_invoice',
            'partner_id': self.partner.id,
            'invoice_line_ids': [(0, 0, {
                'product_id': self.product.id,
                'quantity': 1,
                'price_unit': 100.0,
            })],
        })
        invoice.action_post()
        
        # Test custom withholding logic
        withholding_amount = invoice._get_withholding_tax_amount()
        self.assertEqual(withholding_amount, 0.0, "Withholding should be zero by default")
        
        # Test rendering the qweb pdf
        # account.account_invoices is the standard report action for invoices
        report = self.env['ir.actions.report']._render_qweb_pdf('account.account_invoices', res_ids=invoice.ids)
        self.assertTrue(report[0], "PDF should be generated successfully.")
