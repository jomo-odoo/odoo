from odoo import models, fields, api

class AccountMove(models.Model):
    _inherit = 'account.move'

    # Any helper methods needed for the specific template computations
    # such as specific withholding tax fetching, can be added here.
    
    def _get_withholding_tax_amount(self):
        self.ensure_one()
        # This is a placeholder for specific logic to fetch withholding tax,
        # tailored to how Odoo localization handles it.
        # Often it's part of amount_tax, but the user wants it split out.
        # It could be calculated from specific tax lines if withholding taxes have negative amounts.
        withholding = 0.0
        for line in self.line_ids:
            if line.tax_line_id and line.tax_line_id.amount < 0:
                withholding += abs(line.balance)
        return withholding
