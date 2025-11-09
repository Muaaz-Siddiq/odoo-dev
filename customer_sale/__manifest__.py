{
    'name': 'Customer Sale',
    'version': '1.0',
    'summary': 'Add checklist customization for Sale Orders',
    'author': 'Muaaz Siddiq',
    'depends': ['sale_management'],
    'data': [
        'security/ir.model.access.csv',
        'views/sale_checklist_views.xml',
        'views/sale_order_views.xml',
        'data/sale_checklist_data.xml',
    ],
    'installable': True,
    'application': False,
}