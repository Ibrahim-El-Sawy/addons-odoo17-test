{
    'name': "App One",
    'summary': "Property Management",
    'description': "Property Management",
    'author': "Ibrahim",
    'version': '0.1',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/base_view.xml',
        'views/properties_views.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

