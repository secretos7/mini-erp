from odoo import models, fields, api
from odoo.exceptions import UserError

class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    state = fields.Selection(
        selection_add=[('technical_validation', 'Technical Validation')]
    )
    
    needs_technical_validation = fields.Boolean(
        string='Needs Technical Validation',
        compute='_compute_needs_technical_validation'
    )
    
    @api.depends('order_line.product_id')
    def _compute_needs_technical_validation(self):
        for order in self:
            has_complex_products = any(
                line.product_id.is_complex_product 
                for line in order.order_line 
                if line.product_id
            )
            order.needs_technical_validation = has_complex_products
    
    def action_request_technical_validation(self):
        for order in self:
            if order.state != 'draft':
                raise UserError("Only draft quotations can be sent for technical validation!")
            order.write({'state': 'technical_validation'})
        return True
    
    def action_technical_approve(self):
        for order in self:
            order.write({'state': 'draft'})
        return True
    
    def action_technical_reject(self):
        for order in self:
            order.write({'state': 'draft'})
        return True