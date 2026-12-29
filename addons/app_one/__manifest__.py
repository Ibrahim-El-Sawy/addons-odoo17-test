{
    'name': "Property",
    'summary': "Property Management",
    'description': "Property Management",
    'author': "Ibrahim El-Sawy",
    'version': '0.1',
    'application': True,
    'icon' : 'app_one/static/description/main_icon.png',
    'depends': ['base' , 'sale_management', 'account' , 'mail'] ,
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'views/base_view.xml',
        'views/properties_views.xml',
        'views/owner_view.xml',
        'views/sale_order_view.xml',
        'views/building_view.xml',
        'reports/property_report.xml', 
        'views/account_move.xml', 
        'views/property_his_view.xml',
        'wizard/wizard_state_view.xml',
    ],
    'assets' : {
        'web.assets_backend' : ['app_one/static/src/property.css'],
        'web.report_assets_common' : ['app_one/static/src/font.css'],
    },
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

