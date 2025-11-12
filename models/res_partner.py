from odoo import models, fields, api
from datetime import datetime

class ResPartner(models.Model):
    _inherit = 'res.partner'

    loyalty_score = fields.Float(string="Loyalty Score", compute='_compute_loyalty_score')
    transaction_history = fields.Text(string="Transaction History", compute='_compute_transaction_history')
    total_orders = fields.Integer(string="Total Orders", compute='_compute_order_stats')
    last_order_date = fields.Date(string="Last Order Date", compute='_compute_order_stats')
    
    # COMMENT OUT TEMPORARILY - we'll add this back later
    # requires_technical_validation = fields.Boolean(string="Requires Technical Validation", default=False)
    
    @api.depends('sale_order_ids')
    def _compute_loyalty_score(self):
        for partner in self:
            confirmed_orders = partner.sale_order_ids.filtered(lambda so: so.state in ['sale', 'done'])
            partner.loyalty_score = len(confirmed_orders) * 10

    @api.depends('sale_order_ids')
    def _compute_transaction_history(self):
        for partner in self:
            confirmed_orders = partner.sale_order_ids.filtered(lambda so: so.state in ['sale', 'done'])
            
            if not confirmed_orders:
                partner.transaction_history = "No transaction history"
                continue
            
            recent_orders = confirmed_orders.sorted('date_order', reverse=True)[:5]
            
            history_lines = []
            for order in recent_orders:
                history_lines.append(
                    f"• {order.date_order.strftime('%Y-%m-%d')} - {order.name} - "
                    f"Total: {order.amount_total} {order.currency_id.symbol}"
                )
            
            partner.transaction_history = "\n".join(history_lines)

    @api.depends('sale_order_ids')
    def _compute_order_stats(self):
        for partner in self:
            confirmed_orders = partner.sale_order_ids.filtered(lambda so: so.state in ['sale', 'done'])
            partner.total_orders = len(confirmed_orders)
            
            if confirmed_orders:
                partner.last_order_date = max(confirmed_orders.mapped('date_order')).date()
            else:
                partner.last_order_date = False