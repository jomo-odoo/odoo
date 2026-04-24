# from odoo import models, fields, api


# class custom_sales_invoice(models.Model):
#     _name = 'custom_sales_invoice.custom_sales_invoice'
#     _description = 'custom_sales_invoice.custom_sales_invoice'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

