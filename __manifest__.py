{
    'name': "HR Leave Request",

    'summary': "Hr Leave Request",

    'author': "Islam Mahdy",
    'website': "https://github.com/islam-mahdy",


    'category': 'HR',
    'version': '0.1',


    'depends': [
        'base', 'hr', 'mail'
    ],



    'data': [

        'security/security.xml',
        'security/ir.model.access.csv',

        'views/hr_leave_request_views.xml',
        'views/hr_leave_request_type_views.xml',


    ],

    'installable': True,
    'application': True,

}

