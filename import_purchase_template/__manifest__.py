# -*- coding: utf-8 -*-
{
    'name': "Import Purchase Template",

    'summary': """
        This module helps users to import Purchase Order using excel file template.
    """,

    'description': """
        This module helps users to import Purchase Order using excel file template.
    """,

    'author': "Agung Sepruloh",
    'maintainers': ['agungsepruloh'],
    'license': 'AGPL-3',

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/17.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Inventory',
    'version': '19.0.1.0.0',

    # any module necessary for this one to work correctly
    'depends': ['base', 'purchase'],

    # always loaded
    'data': [],

    # only loaded in demonstration mode
    'demo': ['demo/demo_data.xml'],

    'images': ['static/description/banner.gif'],
    'application': True,
    'price': 0.0,
    'currency': 'USD'
}
