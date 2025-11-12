from odoo import models, fields, api

class CustomInvoice(models.Model):
    _name = 'custom.invoice'
    _description = 'Custom Invoice'
    
    name = fields.Char(string='Invoice Number', required=True)
    sale_order_id = fields.Many2one('sale.order', string='Sale Order')
    partner_id = fields.Many2one('res.partner', string='Customer', required=True)
    invoice_date = fields.Date(string='Invoice Date', default=fields.Date.today())
    amount_total = fields.Float(string='Total Amount')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('paid', 'Paid'),
        ('cancelled', 'Cancelled')
    ], string='Status', default='draft')
    
    invoice_line_ids = fields.One2many('custom.invoice.line', 'invoice_id', string='Invoice Lines')

class CustomInvoiceLine(models.Model):
    _name = 'custom.invoice.line'
    _description = 'Custom Invoice Line'
    
    invoice_id = fields.Many2one('custom.invoice', string='Invoice')
    product_id = fields.Many2one('product.product', string='Product')
    quantity = fields.Float(string='Quantity', default=1.0)
    unit_price = fields.Float(string='Unit Price')
    subtotal = fields.Float(string='Subtotal', compute='_compute_subtotal', store=True)
    
    @api.depends('quantity', 'unit_price')
    def _compute_subtotal(self):
        for line in self:
            line.subtotal = line.quantity * line.unit_price