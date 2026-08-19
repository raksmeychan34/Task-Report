{
    'name': 'Task Report',
    'version': '19.0.1.0.0',
    'summary': 'Generate Task Reports',
    'description': """
        A module to generate task reports for accounting management.
    """,
    'author': 'Raksmey',
    'license': 'LGPL-3',
    'category': 'Accounting',
    'depends': ['base', 'account', 'purchase'],
    'data': [
        'security/ir.model.access.csv',
        'views/efiling_sales_wizard_views.xml',
        'views/efiling_purchases_wizard_views.xml',
        'views/withholding_tax_wizard_views.xml',
        'views/task_report_menus.xml',
        
    ],
    'installable': True,
    'application': True,
}