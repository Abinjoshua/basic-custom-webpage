# -*- coding: utf-8 -*-
{
   'name': 'Custom Web Page',
   'version': '19.0.1.0.0',
   'summary': 'A module to create a custom web page in Odoo.',
   'author': 'Cybrosys',
   'website': 'http://www.cybrosys.com',
   'category': 'Website',
   'depends': [
       'base','website',
   ],
   'data': [
       'views/templates.xml',
   ],
   'installable': True,
   'application': True,
   'auto_install': True,
}
