from odoo import models, fields, api
from odoo.exceptions import UserError

class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    custom_invoice_generated = fields.Boolean(string='Invoice Generated', default=False)
    custom_invoice_id = fields.Many2one('custom.invoice', string='Custom Invoice')
    
    def action_generate_custom_invoice(self):
        """Generate a custom invoice"""
        for order in self:
            if order.state != 'sale':
                raise UserError("Only confirmed orders can generate invoices!")
            
            if order.custom_invoice_generated:
                raise UserError("Invoice already generated for this order!")
            
            # Create custom invoice
            invoice_vals = {
                'name': f"INV/{order.name}",
                'sale_order_id': order.id,
                'partner_id': order.partner_id.id,
                'invoice_date': fields.Date.today(),
                'amount_total': order.amount_total,
                'state': 'draft',
            }
            
            # Create invoice lines
            invoice_lines = []
            for line in order.order_line:
                line_vals = {
                    'product_id': line.product_id.id,
                    'quantity': line.product_uom_qty,
                    'unit_price': line.price_unit,
                    'subtotal': line.price_subtotal,
                }
                invoice_lines.append((0, 0, line_vals))
            
            invoice_vals['invoice_line_ids'] = invoice_lines
            
            custom_invoice = self.env['custom.invoice'].create(invoice_vals)
            
            order.write({
                'custom_invoice_generated': True,
                'custom_invoice_id': custom_invoice.id
            })
            
        return True
    
    def action_view_custom_invoice(self):
        """Open the custom invoice"""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Custom Invoice',
            'res_model': 'custom.invoice',
            'res_id': self.custom_invoice_id.id,
            'view_mode': 'form',
            'target': 'current',
        }