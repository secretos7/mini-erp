{
    'name': "ISIL Sales CRM",
    'version': "17.0.1.0.0",
    'category': "Sales",
    'summary': "Custom Sales and CRM enhancements",
    'depends': ["sale_management", "crm", "product"],
    'data': [
        'security/ir.model.access.csv', 
         'views/res_partner_views.xml',
         'views/custom_invoice_views.xml',
         'views/sale_order_views.xml',
         'views/sale_order_technical_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': "LGPL-3",
}