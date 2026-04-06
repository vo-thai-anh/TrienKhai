# -*- coding: utf-8 -*-
{
    'name': 'Nha Sach',
    'version': '1.0',
    'summary': 'Quản lý nhà sách với sách và loại sách',
    'description': 'Module Nha Sach quản lý sách và loại sách, bao gồm 4 chức năng trạng thái sách.',
    'author': ' Võ Thái Anh , Trần Bình',
    'category': 'Sales',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/category_views.xml',
        'views/book_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': False,
}
