# from odoo import http


# class CustomSalesInvoice(http.Controller):
#     @http.route('/custom_sales_invoice/custom_sales_invoice', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/custom_sales_invoice/custom_sales_invoice/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('custom_sales_invoice.listing', {
#             'root': '/custom_sales_invoice/custom_sales_invoice',
#             'objects': http.request.env['custom_sales_invoice.custom_sales_invoice'].search([]),
#         })

#     @http.route('/custom_sales_invoice/custom_sales_invoice/objects/<model("custom_sales_invoice.custom_sales_invoice"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('custom_sales_invoice.object', {
#             'object': obj
#         })

