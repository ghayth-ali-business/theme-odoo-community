{
    'name': 'HEXolution Chatter Position',
    'version': '17.0.1.0.1',
    'category': 'Productivity',
    'summary': 'Chatter beside or below the form, Odoo 17 Chatter Position, Chatter Side, Chatter Bottom',
    'description': """
Each user picks where the chatter sits on a form, in My Preferences: Automatic (Odoo's own
choice, beside the form on wide screens and below it on narrow ones), Below the form, or
Beside the form.
""",
    'maintainer': 'HEXolution DX',
    'website': 'https://hex-solution.com/',
    'support': 'support@hex-solution.com',
    'author': 'HEXolution DX',
    'depends': ['web', 'mail'],
    'data': [
        'views/res_users_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'ghx_chatter_position/static/src/**/*',
        ],
    },
    'license': 'LGPL-3',
}
