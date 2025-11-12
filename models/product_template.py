from odoo import models, fields

class ProductTemplate(models.Model):
    _inherit = 'product.template'
    
    # Simple field to mark products as complex
    is_complex_product = fields.Boolean(string='Complex Product')